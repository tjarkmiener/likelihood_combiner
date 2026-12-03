"""Rich console and ``saetass``-style progress bar utilities for ``lklcom``."""

import sys
import time
from collections.abc import Callable, Iterable, Iterator
from typing import Any

from rich.console import Console
from rich.markup import escape
from rich.progress import (
    BarColumn,
    MofNCompleteColumn,
    Progress,
    SpinnerColumn,
    TextColumn,
    TimeElapsedColumn,
    TimeRemainingColumn,
)
from rich.theme import Theme

from .palette import (
    LKLCOM_BLUE,
    LKLCOM_DARK,
    LKLCOM_GREEN,
    LKLCOM_GREY,
    LKLCOM_MAGENTA,
    LKLCOM_ORANGE,
    LKLCOM_YELLOW,
)

custom_theme = Theme(
    {
        "info": LKLCOM_GREY,
        "warning": LKLCOM_YELLOW,
        "danger": LKLCOM_ORANGE,
        "success": LKLCOM_BLUE,
        "lklcom_yellow": LKLCOM_YELLOW,
        "lklcom_orange": LKLCOM_ORANGE,
        "lklcom_blue": LKLCOM_BLUE,
        "lklcom_grey": LKLCOM_GREY,
        "lklcom_dark": LKLCOM_DARK,
        "lklcom_green": LKLCOM_GREEN,
        "lklcom_magenta": LKLCOM_MAGENTA,
    }
)

console = Console(theme=custom_theme)
if not (console.is_jupyter or sys.stdout.isatty()):
    console.width = 120  # a file, a pipe, a CI log

#: Seconds between updates of the progress bar in notebooks.
NOTEBOOK_REFRESH_INTERVAL = 0.1


class NotebookProgress(Progress):
    """
    Progress bar for notebooks, drawn in an output that is updated in place.

    Rich draws its bar in a widget, which static pages (GitHub, the
    documentation) do not show and which is not refreshed when the bar stops.
    This output is saved with the notebook, in its final state.
    """

    _display = None
    _next_refresh = 0.0

    def start(self) -> None:
        """Display the bar."""
        from IPython.display import display

        self._display = display(self, display_id=True)

    def stop(self) -> None:
        """Leave the bar in its final state."""
        self.refresh()
        self._display = None

    def refresh(self) -> None:
        """Redraw the bar, if it is displayed."""
        if self._display is not None:
            self._next_refresh = time.monotonic() + NOTEBOOK_REFRESH_INTERVAL
            self._display.update(self)

    def update(self, *args, **kwargs) -> None:
        """
        Update a task, redrawing every :py:data:`NOTEBOOK_REFRESH_INTERVAL` s.
        """
        super().update(*args, **kwargs)
        if time.monotonic() >= self._next_refresh:
            self.refresh()


class ProgressBarSingleton:
    """
    Singleton wrapper around ``rich.progress.Progress``
    (:py:class:`NotebookProgress` in notebooks) ensuring only one live display
    is active. Reference counts via :py:meth:`start` and :py:meth:`stop` keep
    the lifecycle clean across nested usages.
    """

    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super().__new__(cls)
            cls._instance._ref_count = 0
            cls._instance._progress = None
        return cls._instance

    def _ensure_progress(self):
        if self._progress is None:
            progress_class = NotebookProgress if console.is_jupyter else Progress
            self._progress = progress_class(
                SpinnerColumn(spinner_name="dots", style=LKLCOM_YELLOW),
                TextColumn("[progress.description]{task.description}"),
                BarColumn(
                    bar_width=None,
                    complete_style=LKLCOM_BLUE,
                    finished_style=LKLCOM_BLUE,
                    pulse_style=LKLCOM_BLUE,
                ),
                MofNCompleteColumn(),
                TextColumn("{task.fields[metrics]}"),
                TimeElapsedColumn(),
                TextColumn("<"),
                TimeRemainingColumn(),
                console=console,
                transient=False,
            )

    def start(self):
        self._ensure_progress()
        if self._ref_count == 0:
            self._progress.start()
        self._ref_count += 1

    def stop(self):
        if self._ref_count > 0:
            self._ref_count -= 1
        if self._ref_count == 0 and self._progress is not None:
            self._progress.stop()
            self._progress = None

    def add_task(self, description: str, **kwargs):
        self._ensure_progress()
        kwargs.setdefault("metrics", "")
        return self._progress.add_task(description, **kwargs)

    def update(self, *args, **kwargs):
        self._ensure_progress()
        return self._progress.update(*args, **kwargs)

    def remove_task(self, task_id):
        if self._progress is not None:
            self._progress.remove_task(task_id)


def create_progress_bar() -> ProgressBarSingleton:
    """
    Return the singleton progress bar manager for ``lklcom``.

    Returns
    -------
    ProgressBarSingleton
        A singleton acting as a ``rich.progress.Progress`` proxy.
    """
    return ProgressBarSingleton()


def format_simulation_label(simulation: int | str) -> str:
    """Return a human-readable simulation label (``data`` or ``simu_<N>``)."""
    try:
        sim_idx = int(simulation)
    except (TypeError, ValueError):
        return str(simulation)
    return "data" if sim_idx <= 0 else f"simu_{sim_idx}"


def _iter_with_progress(
    items: Iterable[Any],
    description: str,
    label_name: str = "item",
    label_fn: Callable[[Any], str] = str,
    quiet: bool | None = None,
    min_items: int = 1,
) -> Iterator[Any]:
    """Yield items while showing a ``saetass``-style progress bar unless quiet."""
    from .output import is_quiet

    item_list = list(items)
    hide = (is_quiet() if quiet is None else bool(quiet)) or len(item_list) < min_items
    if hide:
        yield from item_list
        return

    progress = create_progress_bar()
    progress.start()
    try:
        task_id = progress.add_task(
            f"[bold cyan]{escape(description)}",
            total=len(item_list),
            completed=0,
            metrics=f"[dim]{escape(label_name)}:[/] {escape(str(label_fn(item_list[0])))}",
        )
        for idx, item in enumerate(item_list, start=1):
            progress.update(
                task_id,
                metrics=f"[dim]{escape(label_name)}:[/] {escape(str(label_fn(item)))}",
            )
            yield item
            progress.update(task_id, completed=idx)
    finally:
        progress.stop()


def track_simulations(
    simulations: Iterable[int | str],
    description: str = "Simulating",
    quiet: bool | None = None,
) -> Iterator[int | str]:
    """
    Iterate over ``simulations`` while displaying a ``saetass``-style progress bar.

    Parameters
    ----------
    simulations : iterable of int or str
        Simulation indices (or identifiers) to iterate through.
    description : str, optional
        Task label shown on the left of the progress bar.
    quiet : bool or None, optional
        If ``True``, suppress the progress bar; if ``None``, follow
        :py:func:`~lklcom.cli.output.is_quiet`.

    Yields
    ------
    int or str
        Elements from ``simulations`` in order.
    """
    return _iter_with_progress(
        simulations,
        description=description,
        label_name="sim",
        label_fn=format_simulation_label,
        quiet=quiet,
    )
