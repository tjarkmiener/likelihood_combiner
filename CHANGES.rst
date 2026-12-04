lklcom v1.0.0 (2026-12-04)
==========================


API Changes
-----------

- Move the Python package to ``src/lklcom`` (renaming the import namespace from ``likelihood_combiner`` to ``lklcom``) and standardize all command-line scripts under descriptive ``lklcom-*`` names (``lklcom-run-local``, ``lklcom-run-cluster``, ``lklcom-merge-cluster-results``, ``lklcom-convert-root-to-hdf5``, ``lklcom-convert-hdf5-to-root``, ``lklcom-convert-root-limits-to-hdf5``, and ``lklcom-reduce-gloryduck-files``). [`#28 <https://github.com/tjarkmiener/lklcom/pull/28>`__]

- Rename the ``gLike`` text conversion command-line scripts from ``*-root-*`` to ``*-txt-*`` (``lklcom-convert-txt-to-hdf5``, ``lklcom-convert-hdf5-to-txt``, and ``lklcom-convert-txt-limits-to-hdf5``) and update documentation and docstrings accordingly. [`#37 <https://github.com/tjarkmiener/lklcom/pull/37>`__]


Bug Fixes
---------

- Read PyTables columns directly via ``table.col(...)`` instead of iterating through ``table.cols._f_col(...)`` (preventing multi-GiB buffer allocations under NumPy 2 / PyTables 3.11 that could trigger ``MemoryError`` during documentation builds), and close HDF5 files with context managers. [`#42 <https://github.com/tjarkmiener/lklcom/pull/42>`__]


Data Model Changes
------------------


New Features
------------

- Adds the changelog system to the LklCom repository following CTLearn and ctapipe. The changelog is generated from the ``docs/changes`` directory, which contains ``{PR_number}.{type}.rst`` files that describe new features, bug fixes, and other changes in a structured format. [`#19 <https://github.com/tjarkmiener/lklcom/pull/19>`__]

- Add structured ``Rich`` logging and ``saetass``-style simulation and I/O progress bars via ``lklcom.cli`` (configurable through ``LKLCOM_LOG_LEVEL``, ``LKLCOM_QUIET``, ``set_log_level``, ``set_quiet``, ``set_rich_logging``, and ``track_simulations``). [`#43 <https://github.com/tjarkmiener/lklcom/pull/43>`__]


Maintenance
-----------

- Migrated package configuration from ``setup.py`` to ``pyproject.toml`` with ``setuptools_scm``, raised the minimum Python version to ``>=3.12``, and updated the GitHub Actions CI matrix to test Python 3.12 on Linux and macOS and Python 3.13–3.15 on Linux. [`#20 <https://github.com/tjarkmiener/lklcom/pull/20>`__]

- Added Pixi-based installation and development environment setup, updated user and developer installation instructions for Pixi and pip, and added Pixi environments to CI. [`#21 <https://github.com/tjarkmiener/lklcom/pull/21>`__]

- Build and deploy documentation to GitHub Pages on ``main`` and release tags via GitHub Actions, replacing Read the Docs. [`#25 <https://github.com/tjarkmiener/lklcom/pull/25>`__]

- Switch documentation to the PyData Sphinx Theme structured into User Guide, Developer Guide, and API Docs, and add the ``documentation-only`` pull request CI label. [`#27 <https://github.com/tjarkmiener/lklcom/pull/27>`__]

- Add the Publication & Citation documentation section, ``CITATION.cff``, downloadable Gloryduck JCAP BibTeX (``IOPEXPORT_BIB_GLORYDUCK.bib``), and author/maintainer profile. [`#33 <https://github.com/tjarkmiener/lklcom/pull/33>`__]

- Add downloadable Zenodo software BibTeX (``ZENODOEXPORT_BIB_LKLCOM.bib``) to the repository, documentation, and ``README.rst``. [`#34 <https://github.com/tjarkmiener/lklcom/pull/34>`__]

- Configure ``pre-commit`` hooks with ``codespell`` and ``ruff``, add them to the ``dev`` dependencies, and gate the CI ``docs``, ``pip``, and ``pixi`` jobs on a ``lint`` job. [`#35 <https://github.com/tjarkmiener/lklcom/pull/35>`__]

- Format codebase and resolve ``pre-commit``, ``codespell``, and ``ruff`` lint findings across ``lklcom`` and documentation. [`#36 <https://github.com/tjarkmiener/lklcom/pull/36>`__]

- Remove legacy Anaconda packaging configuration and references, and note in the user installation instructions that Anaconda packaging is not supported anymore. [`#38 <https://github.com/tjarkmiener/lklcom/pull/38>`__]

- Move the test suite into ``src/lklcom/tests`` removing the placeholder test, add unit tests covering basic package usage, and replace removed NumPy ``np.int``/``np.float`` aliases. [`#39 <https://github.com/tjarkmiener/lklcom/pull/39>`__]

- Add a documentation version switcher supporting ``dev``, ``stable``, release tags, and ``legacy (readthedocs)`` with theme-matched badge colors. [`#40 <https://github.com/tjarkmiener/lklcom/pull/40>`__]

- Convert the basic usage tutorial notebook into an executable Sphinx-Gallery Python example under ``examples/tutorials/`` that runs during documentation builds, replacing ``nbsphinx``. [`#41 <https://github.com/tjarkmiener/lklcom/pull/41>`__]

- Update the GitHub Pages deployment workflow so release tag builds on ``main`` also refresh the ``main`` (``dev``) and root documentation directories with the released version string while preserving the ``dev`` version switcher state. [`#42 <https://github.com/tjarkmiener/lklcom/pull/42>`__]


Refactoring and Optimization
----------------------------
