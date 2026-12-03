"""Basic end-to-end unit tests matching the basic usage tutorial."""

import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

import lklcom


def test_sigmav_range_and_sensitivity(sigmav_grid):
    """Verify ``get_sigmav_range`` bounds and ``compute_sensitivity`` extraction."""
    assert sigmav_grid.shape == (51,)
    assert sigmav_grid[0] == pytest.approx(1e-28)
    assert sigmav_grid[-1] == pytest.approx(1e-18)

    ts_curve = (((np.log10(sigmav_grid) + 26.0) / 1.5) ** 2).astype(np.float32)
    limits, sensitivities = lklcom.sensitivity.compute_sensitivity(
        sigmav_grid, {"100.0": ts_curve}
    )
    assert 1e-28 < limits["100.0"] < 1e-18
    assert sensitivities["100.0"] > 0


def test_io_txt_hdf5_roundtrip(tmp_path, mock_lklcom_h5):
    """Verify exporting to gLike text files and converting back to HDF5."""
    txt_dir = tmp_path / "glike_txt"
    txt_dir.mkdir()
    roundtrip_h5 = tmp_path / "roundtrip.h5"

    lklcom.io.lklcom_to_gLike(mock_lklcom_h5, str(txt_dir), reduce=False)
    lklcom.io.gLike_to_lklcom(str(txt_dir), str(roundtrip_h5), mode="w")

    jfactor_orig = lklcom.jfactor.GeringerSameth(
        channel="bb",
        sources=["Segue1", "UrsaMajorII"],
        collaborations={"IACT": 2.6},
        combination_data=mock_lklcom_h5,
    )
    jfactor_rt = lklcom.jfactor.GeringerSameth(
        channel="bb",
        sources=["Segue1", "UrsaMajorII"],
        collaborations={"IACT": 2.6},
        combination_data=str(roundtrip_h5),
    )
    orig_data = lklcom.reader.LklCom_hdf5(jfactor_orig)(simulation=0)
    rt_data = lklcom.reader.LklCom_hdf5(jfactor_rt)(simulation=0)

    for source in ("Segue1", "UrsaMajorII"):
        assert np.allclose(
            rt_data[source]["IACT"]["masses"], orig_data[source]["IACT"]["masses"]
        )
        assert np.allclose(
            rt_data[source]["IACT"]["sigmav_range"],
            orig_data[source]["IACT"]["sigmav_range"],
        )
        assert np.allclose(
            rt_data[source]["IACT"]["ts_values"],
            orig_data[source]["IACT"]["ts_values"],
        )


def test_cluster_merge_and_plotter(tmp_path, mock_lklcom_h5):
    """Verify ``run_cluster``, ``merge_to_lklcom``, and basic plotting helpers."""
    out_dir = tmp_path / "cluster_out"
    merged_h5 = tmp_path / "merged_results.h5"
    settings = {
        "Data": {
            "buildin_j_factors": "GeringerSameth",
            "j_nuisance": True,
            "simulations": 2,
            "sigmav_min": 1e-28,
            "sigmav_max": 1e-18,
            "sigmav_nPoints": 51,
        },
        "Configuration": {
            "channels": ["bb"],
            "sources": ["Segue1", "UrsaMajorII"],
            "collaborations": {"IACT": 2.6},
        },
    }

    for simulation in range(3):
        lklcom.cluster.run_cluster(
            settings=settings,
            channel="bb",
            input=mock_lklcom_h5,
            output=str(out_dir),
            simulation=simulation,
        )

    lklcom.io.merge_to_lklcom(str(out_dir), str(merged_h5))

    for key in ("bb/sigmavULs", "bb/sigmavULs_Jnuisance"):
        df = pd.read_hdf(merged_h5, key=key)
        assert list(df["masses"]) == [100.0, 1000.0]
        assert np.all(np.isfinite(df["data"]))

    plt.switch_backend("Agg")
    fig, ax = plt.subplots()
    try:
        lklcom.plotter.plot_thermal_relic(ax=ax)
        lklcom.plotter.plot_sigmav_ULs_from_hdf5("bb", str(merged_h5), ax=ax)
        lklcom.plotter.plot_sigmav_CLbands_from_hdf5("bb", str(merged_h5), ax=ax)
        lklcom.plotter.plot_sigmav_CLbands_as_lines_from_hdf5(
            "bb", str(merged_h5), ax=ax
        )
        assert len(ax.lines) > 0
    finally:
        plt.close(fig)


@pytest.mark.skipif(
    sys.platform != "linux", reason="run_local uses Linux fork multiprocessing"
)
def test_run_local(tmp_path, mock_lklcom_h5):
    """Verify ``run_local`` multiprocessing writes combined upper limits to HDF5."""
    out_file = tmp_path / "local_results.h5"
    settings = {
        "Hardware": {"cpu_counts": 2},
        "Data": {
            "buildin_j_factors": "GeringerSameth",
            "j_nuisance": True,
            "simulations": 2,
            "sigmav_min": 1e-28,
            "sigmav_max": 1e-18,
            "sigmav_nPoints": 51,
        },
        "Configuration": {
            "channels": ["bb"],
            "sources": ["Segue1", "UrsaMajorII"],
            "collaborations": {"IACT": 2.6},
        },
    }

    lklcom.local.run_local(
        settings=settings, input=mock_lklcom_h5, output=str(out_file)
    )

    df = pd.read_hdf(out_file, key="bb/sigmavULs_Jnuisance")
    for col in ("data", "simu1", "simu2"):
        assert col in df.columns
        assert np.all(np.isfinite(df[col]))
