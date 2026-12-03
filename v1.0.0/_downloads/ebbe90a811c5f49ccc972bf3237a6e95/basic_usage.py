"""
**Tutorial 1** Basic usage of ``lklcom``
========================================

Walk through J-factor handling, likelihood readers, stacked dark matter
analyses, and upper-limit plotting using the Gloryduck mock dataset.
"""

######################################################################
# Import libraries
# ----------------
#
# First, we need to import some libraries.

import os
import shutil
import sys
import urllib.request
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

import lklcom
from lklcom.cli import track_simulations
from lklcom.utils import get_sigmav_range

######################################################################
# Paths to input and output files
# -------------------------------
#
# For this walk-through we are using mock data produced with ``gLike`` and
# translated into the ``lklcom`` HDF5 format via ``lklcom.io.gLike_to_lklcom``
# (or ``lklcom-convert-txt-to-hdf5`` on the command line). However, ``lklcom``
# can also read directly from the ``.txt`` files produced by ``gLike``.
#
# If this script runs inside a repository checkout, it reads
# ``input/mock_data.hdf5`` directly. Otherwise, or when
# ``LKLCOM_TUTORIAL_DATA_DIR`` is set, it caches and uses ``mock_data.hdf5``
# in that directory. Set ``LKLCOM_TUTORIAL_SIMULATIONS`` (``1`` to ``30``) to
# limit the number of mock simulations for faster test runs.

NUM_SIMULATIONS = int(os.environ.get("LKLCOM_TUTORIAL_SIMULATIONS", "30"))
if not 1 <= NUM_SIMULATIONS <= 30:
    raise ValueError("LKLCOM_TUTORIAL_SIMULATIONS must be an integer between 1 and 30")

MOCK_DATA_URL = (
    "https://raw.githubusercontent.com/tjarkmiener/lklcom/main/input/mock_data.hdf5"
)
mock_path = None
if "LKLCOM_TUTORIAL_DATA_DIR" not in os.environ:
    cwd = Path.cwd().resolve()
    search_roots = [cwd, *cwd.parents]
    script_file = globals().get("__file__") or (sys.argv[0] if sys.argv else None)
    if script_file:
        script_dir = Path(script_file).resolve().parent
        search_roots.extend((script_dir, *script_dir.parents))
    for root in dict.fromkeys(search_roots):
        candidate = root / "input" / "mock_data.hdf5"
        if candidate.is_file():
            mock_path = candidate
            break

if mock_path is None:
    data_dir = (
        Path(
            os.environ.get(
                "LKLCOM_TUTORIAL_DATA_DIR",
                str(Path.home() / ".cache" / "lklcom" / "tutorial-data"),
            )
        )
        .expanduser()
        .resolve()
    )
    data_dir.mkdir(parents=True, exist_ok=True)
    mock_path = data_dir / "mock_data.hdf5"
    if not mock_path.is_file():
        print(f"Downloading mock dataset to {mock_path} ...")
        urllib.request.urlretrieve(MOCK_DATA_URL, mock_path)

mock_file = str(mock_path)

OUTPUT_ROOT = (
    Path(
        os.environ.get(
            "LKLCOM_TUTORIAL_OUTPUT_DIR",
            str(Path.home() / ".cache" / "lklcom" / "tutorial-output"),
        )
    )
    .expanduser()
    .resolve()
)
output_path = OUTPUT_ROOT / "basic_usage"
shutil.rmtree(output_path, ignore_errors=True)
output_path.mkdir(parents=True, exist_ok=True)
output_file_path = OUTPUT_ROOT / "basic_usage_results.hdf5"
output_file_path.unlink(missing_ok=True)

output_dir = str(output_path)
output_file = str(output_file_path)

######################################################################
# J-Factor handling
# -----------------
#
# The J-Factor is handled via an abstract class, which holds the common
# functions. Three different subclasses are currently implemented. Two
# subclasses handle retrieving the J-Factors with built-in sets (Bonnivard
# et al. and Geringer-Sameth et al.). If you would like to use your own
# J-Factor set, you can hardcode the values in the ``Custom`` subclass or
# implement another subclass.

# You can init with an array of sources and a dictionary of collaborations/instruments.
# The values of this dictionary should hold the angular cut the instrument
# is applying during data reduction.
geringer_jfactor = lklcom.jfactor.GeringerSameth(
    channel="tautau",
    sources=["Segue1", "Draco", "UrsaMajorII"],
    collaborations={"IACT": 0.12, "MAGIC": 0.1, "HAWC": 2.6},
)
print(geringer_jfactor)
print(geringer_jfactor.get_logJ())
print(geringer_jfactor.get_DlogJ())

# An optional argument is "combination_data". Here you can pass in the data input.
# It will parse through your input file (or input dir for gLike files) and select only
# valid J-Factors.
geringer_jfactor = lklcom.jfactor.GeringerSameth(
    channel="bb",
    sources=["Segue1", "Draco"],
    collaborations={"IACT": 2.6},
    combination_data=mock_file,
)
print(geringer_jfactor)
print(geringer_jfactor.get_logJ())
print(geringer_jfactor.get_DlogJ())

# The Bonnivard subclass works the same.
bonnivard_jfactor = lklcom.jfactor.Bonnivard(
    channel="mumu",
    sources=["UrsaMajorII"],
    collaborations={"IACT": 0.1},
    combination_data=mock_file,
    precision=4,
)
print(bonnivard_jfactor)
print(bonnivard_jfactor.get_logJ())
print(bonnivard_jfactor.get_DlogJ())

# To hardcode the values, you can call the Custom subclass.
custom_logJ = {"Segue1": {"IACT": 19.25}}
custom_DlogJ = {"Segue1": {"IACT": 0.25}}
custom_jfactor = lklcom.jfactor.Custom(
    logJ=custom_logJ, DlogJ=custom_DlogJ, channel="mumu"
)
print(custom_jfactor)
print(custom_jfactor.get_logJ())
print(custom_jfactor.get_DlogJ())

######################################################################
# Likelihood reading
# ------------------
#
# Reading is handled by the abstract ``LklCom`` reader class, which provides
# three subclasses. The recommended subclasses are ``LklCom_hdf5`` for an
# ``lklcom`` HDF5 file and ``LklCom_txtdir`` for ``gLike`` ``.txt`` files in
# one directory. Those are the most efficient ones, because they only read
# the tables when they are needed and free the memory afterwards.
# ``LklCom_custom`` should only be used to hardcode values.

# In this walk-through we only demonstrate the usage with the lklcom hdf5 file.
lklcom_reader_geringer = lklcom.reader.LklCom_hdf5(
    LklCom_jfactor_class=geringer_jfactor
)
# This is reading the data table.
data = lklcom_reader_geringer()
print(data)

lklcom_reader_bonnivard = lklcom.reader.LklCom_hdf5(
    LklCom_jfactor_class=bonnivard_jfactor
)
# This is reading the table for simulation nr. 15
data = lklcom_reader_bonnivard(simulation=15)
print(data)

lklcom_reader_custom = lklcom.reader.LklCom_hdf5(
    LklCom_jfactor_class=custom_jfactor, combination_data=mock_file
)
# This is reading the table for simulation nr. 25
data = lklcom_reader_custom(simulation=25)
print(data)

######################################################################
# DM-related stacked analysis
# ---------------------------
#
# Now, we can combine the data via the ``combiner`` function. It should be
# called with a ``sigmav`` range, an ``LklCom`` reader class, and an output
# directory.

# Get the standard sigmav range used for GloryDuck.
# However, custom sigmav ranges can be selected.
sigmav_range = get_sigmav_range()
print(sigmav_range)
# Call the combiner function to calculate the UL across simulations.
lklcom.combiner(
    sigmav_range=sigmav_range,
    LklCom_reader_class=lklcom_reader_geringer,
    output=output_dir,
    simulations=np.arange(NUM_SIMULATIONS + 1),
)

# Merge the output files into one single hdf5 containing all ULs
lklcom.io.merge_to_lklcom(output_dir, output_file)

######################################################################
# The stacked analysis can also be performed via ``run_cluster()``, which was
# initially created to run SLURM jobs on a computing farm. You can also run
# the cluster script on the command line:
#
# .. code-block:: shell
#
#     lklcom-run-cluster [config/example_config.yml] [--channel CHANNEL] \
#         [--input INPUT_PATH] [--output OUTPUT_DIR] [--simulation SIMULATION]

# Minimum settings for the combination.
settings = {
    "Data": {
        "buildin_j_factors": "GeringerSameth",
        "j_nuisance": True,
        "simulations": NUM_SIMULATIONS,
    },
    "Configuration": {
        "sources": ["Segue1", "UrsaMajorII"],
        "collaborations": {"IACT": 2.6},
    },
}
# Run the cluster function with the basic settings.
for simulation in track_simulations(
    np.arange(settings["Data"]["simulations"] + 1), description="Cluster [WW]"
):
    lklcom.cluster.run_cluster(
        settings=settings,
        channel="WW",
        input=mock_file,
        output=output_dir,
        simulation=simulation,
    )

# Merge the output files into one single hdf5 containing all ULs
lklcom.io.merge_to_lklcom(output_dir, output_file)

######################################################################
# Parallel processing via the local script
# ----------------------------------------
#
# It is highly recommended to use the local script to automatically set up
# parallel processing for your analysis via Python multiprocessing. You can
# run the local script on the command line:
#
# On Linux:
#
# .. code-block:: shell
#
#     lklcom-run-local [config/example_config.yml] [--input INPUT_PATH] [--output OUTPUT_FILE]
#
# On macOS or Windows:
#
# .. code-block:: shell
#
#     python scripts/local.py [config/example_config.yml] [--input INPUT_PATH] [--output OUTPUT_FILE]
#
# Plot the ``sigmav`` upper limits
# --------------------------------
#
# The ``lklcom.plotter`` module provides functions to plot the results from
# the output HDF5 file.

channels_LaTex = {
    "bb": r"b\bar{b}",
    "tautau": r"\tau^{+}\tau^{-}",
    "mumu": r"\mu^{+}\mu^{-}",
    "tt": r"t\bar{t}",
    "WW": r"W^{+}W^{-}",
    "gammagamma": r"\gamma\gamma",
    "hh": "hh",
    "ZZ": "ZZ",
    "ee": r"e^{+}e^{-}",
}

channels = ["bb", "WW"]

for channel in channels:
    fig, ax = plt.subplots()

    if channel != "gammagamma":
        ax = lklcom.plotter.plot_thermal_relic(ax=ax)

    ax = lklcom.plotter.plot_sigmav_ULs_from_hdf5(
        file=output_file, channel=channel, ax=ax, label="magic comb"
    )
    ax = lklcom.plotter.plot_sigmav_CLbands_from_hdf5(
        file=output_file, channel=channel, ax=ax
    )

    if channel != "gammagamma":
        ax.set_xbound(lower=100.0, upper=100000.0)
        ax.set_ybound(lower=1e-28, upper=1e-20)
    else:
        ax.set_xbound(lower=100.0, upper=25000.0)
        ax.set_ybound(lower=1e-30, upper=1e-20)

    ax.text(
        0.85,
        0.1,
        rf"$\chi\chi \to {channels_LaTex[str(channel)]}$",
        fontsize=15,
        horizontalalignment="center",
        verticalalignment="center",
        transform=ax.transAxes,
    )
    plt.title("lklcom magic mock")
    plt.show()
