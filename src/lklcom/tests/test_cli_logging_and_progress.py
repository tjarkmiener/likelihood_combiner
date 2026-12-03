"""Tests for ``lklcom.cli`` Rich logging and progress bars."""

import io
import logging
import sys

import pytest

import lklcom
from lklcom.cli.output import (
    LOGGER_NAME,
    is_quiet,
    plural,
    set_log_level,
    set_quiet,
    set_rich_logging,
)
from lklcom.cli.progress import (
    ProgressBarSingleton,
    format_simulation_label,
    track_simulations,
)


def test_plural():
    """Verify singular, default plural, and irregular plural formatting."""
    assert plural(1, "simulation") == "1 simulation"
    assert plural(0, "simulation") == "0 simulations"
    assert plural(3, "simulation") == "3 simulations"
    assert plural(2, "entry", "entries") == "2 entries"


def test_format_simulation_label():
    """Verify data and simulation index formatting."""
    assert format_simulation_label(-1) == "data"
    assert format_simulation_label(0) == "data"
    assert format_simulation_label(2) == "simu_2"
    assert format_simulation_label("custom") == "custom"


def test_quiet_state_and_env(monkeypatch):
    """Verify ``set_quiet``, ``LKLCOM_QUIET``, and invalid value handling."""
    try:
        set_quiet(None)
        monkeypatch.delenv("LKLCOM_QUIET", raising=False)
        assert is_quiet() is False

        monkeypatch.setenv("LKLCOM_QUIET", "true")
        assert is_quiet() is True

        monkeypatch.setenv("LKLCOM_QUIET", "0")
        assert is_quiet() is False

        set_quiet(True)
        assert is_quiet() is True

        set_quiet(None)
        monkeypatch.setenv("LKLCOM_QUIET", "invalid")
        with pytest.raises(ValueError, match="LKLCOM_QUIET"):
            is_quiet()
    finally:
        set_quiet(None)


def test_log_level_and_propagation(caplog):
    """Verify ``set_log_level`` and disabling Rich logging for root propagation."""
    pkg_logger = logging.getLogger(LOGGER_NAME)
    child_logger = logging.getLogger(f"{LOGGER_NAME}.test_child")
    try:
        set_log_level("DEBUG")
        assert pkg_logger.level == logging.DEBUG

        set_log_level(logging.WARNING)
        assert pkg_logger.level == logging.WARNING

        with pytest.raises(ValueError):
            set_log_level("NOT_A_LEVEL")

        set_log_level("INFO")
        set_rich_logging(False)
        with caplog.at_level(logging.INFO, logger=LOGGER_NAME):
            child_logger.info("propagated info message")
        assert "propagated info message" in caplog.text
    finally:
        set_rich_logging(True)
        set_log_level("INFO")


def test_track_simulations_renders_and_cleans_up(monkeypatch):
    """Verify progress bar rendering onto stdout and ref-count cleanup."""
    buf = io.StringIO()
    monkeypatch.setattr(sys, "stdout", buf)
    try:
        set_quiet(False)
        visited = list(track_simulations([0, 1, 2], description="Cluster [WW]"))
        assert visited == [0, 1, 2]
        output = buf.getvalue()
        assert "Cluster [WW]" in output
        assert "3/3" in output
        assert ProgressBarSingleton._instance._ref_count == 0
    finally:
        set_quiet(None)


def test_track_simulations_cleans_up_on_exception(monkeypatch):
    """Verify singleton ref-count resets even when iteration raises."""
    buf = io.StringIO()
    monkeypatch.setattr(sys, "stdout", buf)
    try:
        set_quiet(False)
        with pytest.raises(RuntimeError, match="boom"):
            for sim in track_simulations([0, 1], description="Failing"):
                if sim == 1:
                    raise RuntimeError("boom")
        assert ProgressBarSingleton._instance._ref_count == 0
    finally:
        set_quiet(None)


def test_combiner_multi_simulation_outputs(mock_lklcom_h5, sigmav_grid, tmp_path):
    """Verify multi-simulation ``combiner`` writes all expected HDF5 files."""
    out_dir = tmp_path / "combiner_out"
    out_dir.mkdir()
    jfactor = lklcom.jfactor.GeringerSameth(
        channel="bb",
        sources=["Segue1", "UrsaMajorII"],
        collaborations={"IACT": 2.6},
        combination_data=mock_lklcom_h5,
        jnuisance=True,
    )
    reader = lklcom.reader.LklCom_hdf5(
        LklCom_jfactor_class=jfactor,
        channel="bb",
        combination_data=mock_lklcom_h5,
    )

    lklcom.combiner(sigmav_grid, reader, str(out_dir), simulations=[0, 1, 2])

    assert (out_dir / "bb_data.h5").is_file()
    assert (out_dir / "bb_simu1.h5").is_file()
    assert (out_dir / "bb_simu2.h5").is_file()
