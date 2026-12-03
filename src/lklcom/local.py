"""
local.py
========
Function to automatically set up multiprocessing (only Linux supported)
"""

import argparse
import logging
import os
import queue
import sys
import time
from multiprocessing import Manager, Process

import numpy as np
import pandas as pd
import yaml
from rich.markup import escape

import lklcom
from lklcom.cli.output import is_quiet, plural
from lklcom.cli.progress import create_progress_bar, format_simulation_label
from lklcom.combiner import combiner
from lklcom.utils import *

__all__ = ["run_local"]

logger = logging.getLogger(__name__)


def run_local(settings, input, output, quiet=None):
    """
    Run LklCom on a local linux machine. Support multiprocessing.
    This function only works for linux users, because MacOS or Windows don't allow you to set up multiprocessing this way.
    See: https://www.pythonforthelab.com/blog/differences-between-multiprocessing-windows-and-linux/

    Also available as the ``lklcom-run-local`` command-line script.

    Parameters
    ----------
    settings: dict
        settings of the combination, following the minimum skeleton (see example config file for more documentation):
        {'Hardware' : {'cpu_counts': `int`},
        'Data' : {'buildin_j_factors': `string`, 'j_nuisance': `boolean`, 'simulations': `int`},
        'Configuration' : {'channels': `numpy.ndarray of type string`, 'sources': `numpy.ndarray of type string`, 'collaborations': `dictionary`}}
    input: str
        path to the input file or directory
    output: str
        path to the output hdf5 file
    quiet: bool or None, optional
        Whether to hide progress bars. Default is ``None`` (follows
        :py:func:`lklcom.cli.output.is_quiet`).
    """

    # Constructing in the the sigmav range and spacing
    sigmav_range = get_sigmav_range()
    # Overwriting from the settings, if provided.
    if (
        "sigmav_min" in settings["Data"]
        and "sigmav_max" in settings["Data"]
        and "sigmav_nPoints" in settings["Data"]
    ):
        sigmav_range = get_sigmav_range(
            settings["Data"]["sigmav_min"],
            settings["Data"]["sigmav_max"],
            settings["Data"]["sigmav_nPoints"],
            3,
        )

    show_progress = not (is_quiet() if quiet is None else bool(quiet))

    for channel in settings["Configuration"]["channels"]:
        # Initializing of the LklCom jfactor class
        if "buildin_j_factors" not in settings["Data"]:
            settings["Data"]["buildin_j_factors"] = "GeringerSameth"

        if settings["Data"]["buildin_j_factors"] == "GeringerSameth":
            LklCom_jfactor_class = lklcom.jfactor.GeringerSameth(
                channel=channel,
                sources=settings["Configuration"]["sources"],
                collaborations=settings["Configuration"]["collaborations"],
                combination_data=input,
                jnuisance=settings["Data"]["j_nuisance"],
            )
        elif settings["Data"]["buildin_j_factors"] == "Bonnivard":
            LklCom_jfactor_class = lklcom.jfactor.Bonnivard(
                channel=channel,
                sources=settings["Configuration"]["sources"],
                collaborations=settings["Configuration"]["collaborations"],
                combination_data=input,
                jnuisance=settings["Data"]["j_nuisance"],
            )
        else:
            LklCom_jfactor_class = lklcom.jfactor.Custom(
                logJ=settings["Data"]["custom_logJ"],
                DlogJ=settings["Data"]["custom_DlogJ"],
                channel=channel,
                jnuisance=settings["Data"]["j_nuisance"],
            )

        if not LklCom_jfactor_class.combination_info:
            logger.error(
                "The selected configuration do not match the data for channel '%s'.",
                channel,
            )
            sys.exit(1)
        # Initializing of the LklCom reader class
        if input.endswith((".h5", ".hdf5")):
            LklCom_reader_class = lklcom.reader.LklCom_hdf5(
                LklCom_jfactor_class=LklCom_jfactor_class
            )
        if os.path.isdir(input):
            LklCom_reader_class = lklcom.reader.LklCom_txtdir(
                LklCom_jfactor_class=LklCom_jfactor_class
            )

        # Set up the hardware settings for the parallel processing
        try:
            cpu_counts = (
                os.cpu_count()
                if settings["Hardware"]["cpu_counts"] == "all"
                or settings["Hardware"]["cpu_counts"] > os.cpu_count()
                else settings["Hardware"]["cpu_counts"]
            )
            if cpu_counts is None:
                raise KeyError
        except KeyError:
            cpu_counts = 1
        if "simulations" in settings["Data"]:
            simulations = int(settings["Data"]["simulations"] + 1)
        else:
            simulations = 1
        cpu_counts = min(cpu_counts, simulations)

        logger.info(
            "Running local combination for channel '%s': %s on %s (j_nuisance=%s)",
            channel,
            plural(simulations, "simulation"),
            plural(cpu_counts, "worker process", "worker processes"),
            settings["Data"]["j_nuisance"],
        )

        # Set up all processes
        # Create a multiprocessing.Manager dict to share memory between the parallel processes
        channel_start = time.perf_counter()
        with Manager() as manager:
            sigmavULs = manager.dict()
            sigmavULs_Jnuisance = manager.dict()
            progress_queue = manager.Queue()

            parallel_simulations = np.array_split(np.arange(0, simulations), cpu_counts)
            jobs = []
            for parallel_simulation in parallel_simulations:
                process = Process(
                    target=combiner,
                    args=(
                        sigmav_range,
                        LklCom_reader_class,
                        output,
                        sigmavULs,
                        sigmavULs_Jnuisance,
                        None,
                        None,
                        parallel_simulation,
                        True,
                        progress_queue,
                    ),
                )
                jobs.append(process)

            progress = None
            task_id = None
            completed_count = 0
            try:
                # Start all worker processes before starting Rich's Live refresh thread
                # to avoid fork()-with-threads deadlocks on Linux.
                for j in jobs:
                    j.start()

                if show_progress:
                    progress = create_progress_bar()
                    progress.start()
                    task_id = progress.add_task(
                        f"[bold cyan]{escape(f'Combining [{channel}]...')}",
                        total=simulations,
                        completed=0,
                        metrics="[dim]sim:[/] starting",
                    )

                while completed_count < simulations and (
                    any(j.is_alive() for j in jobs) or not progress_queue.empty()
                ):
                    try:
                        sim_id = progress_queue.get(timeout=0.05)
                    except queue.Empty:
                        continue
                    completed_count += 1
                    if progress is not None:
                        progress.update(
                            task_id,
                            completed=completed_count,
                            metrics=f"[dim]sim:[/] {format_simulation_label(sim_id)}",
                        )

                for j in jobs:
                    j.join()
            except KeyboardInterrupt:
                logger.warning(
                    "Caught keyboard interrupt, terminating worker processes..."
                )
                for j in jobs:
                    j.terminate()
                for j in jobs:
                    j.join()
                raise
            finally:
                if progress is not None:
                    progress.stop()

            failed = [j.exitcode for j in jobs if j.exitcode not in (0, None)]
            if failed:
                raise RuntimeError(
                    f"Worker process(es) failed for channel '{channel}' "
                    f"with exit code(s) {failed}"
                )

            # Convert multiprocessing.managers.DictProxy to python 'dict'
            sigmavULs = dict(sigmavULs)
            sigmavULs_Jnuisance = dict(sigmavULs_Jnuisance)

        svUL = {"masses": sigmavULs[f"{channel}_masses"]}
        for key, value in sigmavULs.items():
            if channel in key:
                svUL[key.replace(f"{channel}_", "")] = value
        svUL = pd.DataFrame(data=svUL)
        # Write the panda DataFrames into the hdf5 file
        svUL.to_hdf(output, key=f"{channel}/sigmavULs", mode="a")
        if settings["Data"]["j_nuisance"]:
            svUL_Jnuisance = {"masses": sigmavULs_Jnuisance[f"{channel}_masses"]}
            for key, value in sigmavULs_Jnuisance.items():
                if channel in key:
                    svUL_Jnuisance[key.replace(f"{channel}_", "")] = value
            svUL_Jnuisance = pd.DataFrame(data=svUL_Jnuisance)
            # Write the panda DataFrames into the hdf5 file
            svUL_Jnuisance.to_hdf(
                output, key=f"{channel}/sigmavULs_Jnuisance", mode="a"
            )

        elapsed = time.perf_counter() - channel_start
        logger.info(
            "Finished channel '%s' (%s) in %.3g s (%.3g sims/s) -> %s",
            channel,
            plural(simulations, "simulation"),
            elapsed,
            simulations / elapsed if elapsed > 0.0 else float("inf"),
            output,
        )


def main():
    """
    Command-line interface (``lklcom-run-local``) for ``run_local()``.
    """

    parser = argparse.ArgumentParser(
        description=("Combining likelihoods from different experiments.")
    )
    parser.add_argument(
        "config_file", help="path to YAML configuration file with combining options"
    )
    parser.add_argument("--input", "-i", help="path to input file or directory")
    parser.add_argument("--output", "-o", help="path to output file or directory")

    args = parser.parse_args()

    with open(args.config_file, "r") as config_file:
        config = yaml.safe_load(config_file)

    run_local(settings=config, input=args.input, output=args.output)


if __name__ == "__main__":
    main()
