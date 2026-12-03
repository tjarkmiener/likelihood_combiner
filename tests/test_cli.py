"""Tests for the declared ``lklcom`` console script entry points."""

import importlib.metadata
import sys

import pytest

EXPECTED_CLI_SCRIPTS = {
    "lklcom-run-local",
    "lklcom-run-cluster",
    "lklcom-merge-cluster-results",
    "lklcom-convert-txt-to-hdf5",
    "lklcom-convert-hdf5-to-txt",
    "lklcom-convert-txt-limits-to-hdf5",
    "lklcom-reduce-gloryduck-files",
}


def _get_lklcom_entry_points():
    """Return declared console-script entry points belonging to ``lklcom``."""
    return {
        ep.name: ep
        for ep in importlib.metadata.entry_points(group="console_scripts")
        if ep.dist is not None and ep.dist.name == "lklcom"
    }


def test_console_scripts_registered():
    """Verify the installed distribution exposes the expected CLI script names."""
    assert set(_get_lklcom_entry_points()) == EXPECTED_CLI_SCRIPTS


@pytest.mark.parametrize("script_name", sorted(EXPECTED_CLI_SCRIPTS))
def test_console_script_help(script_name, monkeypatch):
    """Verify each registered CLI script loads and exits cleanly on ``--help``."""
    func = _get_lklcom_entry_points()[script_name].load()
    monkeypatch.setattr(sys, "argv", [script_name, "--help"])
    with pytest.raises(SystemExit) as exc:
        func()
    assert exc.value.code == 0
