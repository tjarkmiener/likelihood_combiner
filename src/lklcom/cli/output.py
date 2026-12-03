"""
Terminal output of ``lklcom``: its log messages and live progress bars, rendered
with `Rich <https://rich.readthedocs.io>`_ on the same console so messages appear
cleanly above active progress bars without breaking them. Rich adapts the output
to the terminal: without one (a file, a pipe, a CI log) it neither animates nor
colors, and it honors ``NO_COLOR`` and ``TERM=dumb`` as well as non-UTF-8
encodings.

Log messages
------------

Every module logs to a child of the ``lklcom`` logger, which has its own Rich
handler and does not pass messages on to the root logger. Its level, ``INFO`` by
default, is configured with :py:func:`set_log_level` or the environment variable
``LKLCOM_LOG_LEVEL`` (a level name, such as ``DEBUG`` or ``WARNING``, or
number), read when ``lklcom`` is imported.

To handle the messages with your own logging configuration instead, call
``set_rich_logging(False)``.

Progress bars
-------------

Progress bars can be suppressed, in order of precedence:

1. for a call, by passing ``quiet=True``;
2. for the whole process, with :py:func:`set_quiet`;
3. through the environment variable ``LKLCOM_QUIET`` (``1``, ``true``, ``yes``,
   or ``on`` hide bars; ``0``, ``false``, ``no``, or ``off`` show them).

By default, progress bars are shown in the main process and hidden in child
worker processes of :py:mod:`multiprocessing`.
"""

import logging
import multiprocessing
import os

from rich.logging import RichHandler

from .progress import console

#: Name of the root ``lklcom`` logger, parent of every module logger.
LOGGER_NAME = "lklcom"

#: Level of the log messages when ``LKLCOM_LOG_LEVEL`` is not set.
DEFAULT_LOG_LEVEL = logging.INFO

_TRUE = frozenset({"1", "true", "yes", "on"})
_FALSE = frozenset({"0", "false", "no", "off"})

_quiet: bool | None = None


def plural(count: int, noun: str, plural_noun: str | None = None) -> str:
    """
    Format ``count`` followed by ``noun`` in singular or plural for log messages.

    Parameters
    ----------
    count : int
        Number of items.
    noun : str
        Singular noun.
    plural_noun : str, optional
        Plural noun. Default is ``None``, meaning ``noun`` followed by ``"s"``.

    Returns
    -------
    str
        For instance ``"1 simulation"`` or ``"3 simulations"``.
    """
    return f"{count} {noun if count == 1 else plural_noun or noun + 's'}"


def set_quiet(quiet: bool | None) -> None:
    """
    Turn ``lklcom`` progress bars off or on for the current process.

    Parameters
    ----------
    quiet : bool or None
        ``True`` to hide bars, ``False`` to show them, or ``None`` to fall back
        to ``LKLCOM_QUIET`` or the default (shown only in the main process).
    """
    global _quiet
    _quiet = None if quiet is None else bool(quiet)


def is_quiet() -> bool:
    """
    Return whether progress bars are currently suppressed for this process.

    Returns
    -------
    bool
        The value set by :py:func:`set_quiet`, else ``LKLCOM_QUIET``, else
        whether the current process is a multiprocessing child process.

    Raises
    ------
    ValueError
        If ``LKLCOM_QUIET`` is set to an unrecognized value.
    """
    if _quiet is not None:
        return _quiet
    value = os.environ.get("LKLCOM_QUIET", "").strip().lower()
    if value in _TRUE:
        return True
    if value in _FALSE:
        return False
    if value:
        raise ValueError(
            f"LKLCOM_QUIET must be one of {sorted(_TRUE | _FALSE)}, got {value!r}."
        )
    return multiprocessing.parent_process() is not None


def _parse_log_level(level: int | str, name: str) -> int:
    """Return numeric logging level for a level name or integer."""
    if isinstance(level, bool) or not isinstance(level, (int, str)):
        raise TypeError(
            f"{name} must be a logging level name or integer, got {type(level).__name__}."
        )
    if isinstance(level, int):
        return level
    text = level.strip()
    if text.isdigit():
        return int(text)
    mapping = logging.getLevelNamesMapping()
    key = text.upper()
    if key in mapping:
        return mapping[key]
    raise ValueError(
        f"{name} must be a logging level such as 'DEBUG', 'INFO' or 'WARNING', "
        "or its number."
    )


def set_log_level(level: int | str) -> None:
    """
    Set the log level for the ``lklcom`` logger hierarchy.

    Parameters
    ----------
    level : int or str
        A :py:mod:`logging` level number (``logging.DEBUG``) or name (``"DEBUG"``).

    Raises
    ------
    TypeError
        If ``level`` is not an ``int`` or ``str``.
    ValueError
        If ``level`` is not a recognized logging level.
    """
    logging.getLogger(LOGGER_NAME).setLevel(_parse_log_level(level, "level"))


_handler = RichHandler(
    console=console, show_path=False, markup=False, rich_tracebacks=False
)


def set_rich_logging(enabled: bool) -> None:
    """
    Render ``lklcom`` log messages with Rich, or propagate them to the root logger.

    Parameters
    ----------
    enabled : bool
        ``True`` (default when ``lklcom`` is imported) to emit via the shared
        ``RichHandler`` without propagating, or ``False`` to detach it and
        propagate records to the root logger.
    """
    logger = logging.getLogger(LOGGER_NAME)
    if enabled:
        if _handler not in logger.handlers:
            logger.addHandler(_handler)
        logger.propagate = False
    else:
        logger.removeHandler(_handler)
        logger.propagate = True


set_rich_logging(True)
set_log_level(os.environ.get("LKLCOM_LOG_LEVEL", "").strip() or DEFAULT_LOG_LEVEL)
