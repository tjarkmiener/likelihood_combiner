"""
CLI output utilities for ``lklcom``.

Provides Rich logging configuration and ``saetass``-style simulation progress
bars shared across interactive, notebook, script, and multiprocessing workflows.
"""

from .output import is_quiet, plural, set_log_level, set_quiet, set_rich_logging
from .progress import (
    console,
    create_progress_bar,
    format_simulation_label,
    track_simulations,
)

__all__ = [
    "console",
    "create_progress_bar",
    "format_simulation_label",
    "is_quiet",
    "plural",
    "set_log_level",
    "set_quiet",
    "set_rich_logging",
    "track_simulations",
]
