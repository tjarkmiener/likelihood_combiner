"""Shared pytest fixtures for the ``lklcom`` test suite."""

import numpy as np
import pytest

import lklcom


@pytest.fixture(scope="session")
def sigmav_grid():
    """Return a compact ascending ``<sigma v>`` grid for fast unit tests."""
    return lklcom.get_sigmav_range(1e-28, 1e-18, 51, 3)


@pytest.fixture(scope="session")
def mock_lklcom_h5(tmp_path_factory, sigmav_grid):
    """Create a synthetic ``lklcom`` HDF5 input file with data and two simulations."""
    h5_path = tmp_path_factory.mktemp("lklcom_input") / "synth_mock.h5"
    ts_curve = (((np.log10(sigmav_grid) + 26.0) / 1.5) ** 2).astype(np.float32)
    lkl_dict = {"100.0": ts_curve, "1000.0": ts_curve * 1.5}

    for source, logJ in [("Segue1", 19.36), ("UrsaMajorII", 19.42)]:
        for sim in (-1, 1, 2):
            lklcom.io.write_to_lklcom(
                collaboration="IACT",
                source=source,
                channel="bb",
                logJ=logJ,
                sigmav_range=sigmav_grid,
                lkl_dict=lkl_dict,
                output_file=str(h5_path),
                mode="a",
                simulation=sim,
            )

    return str(h5_path)
