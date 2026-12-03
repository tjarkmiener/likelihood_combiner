.. _dev-guide:

***************
Developer Guide
***************

.. currentmodule:: likelihood_combiner

Getting Started for Developers
==============================

.. warning::

   The following guide is used only if you want to *develop* the
   ``lklcom`` package; if you just want to use it as a dependency or CLI tool,
   you can install ``lklcom`` from PyPI. See :ref:`user-guide`.


Installation for Developers
---------------------------

As a developer, clone the repository and install ``lklcom`` in development mode.
We support two methods: `Pixi <https://pixi.sh/>`__ and *pip* (with ``conda`` or ``venv``).
Pixi provides the same project-managed environments used by CI.

.. tab-set::

    .. tab-item:: With Pixi

        Install Pixi if needed, then clone the repository and install the
        development environment:

        .. code-block:: shell

            $ git clone https://github.com/tjarkmiener/lklcom.git
            $ cd lklcom
            $ pixi install -e dev

        Useful commands from the repository directory:

        .. code-block:: shell

            $ pixi run -e dev test            # run the test suite
            $ pixi run -e test-py313 test     # run tests with Python 3.13
            $ pixi run -e test-py314 test     # run tests with Python 3.14
            $ pixi run -e test-py315 test     # run tests with Python 3.15 (Linux)
            $ pixi run -e dev make -C docs html
            $ pixi shell -e dev               # open a shell in the dev environment
            $ pixi clean                      # remove Pixi environments

        Pixi targets Linux ``x86_64`` and Apple Silicon macOS. The Python 3.15 test
        environment is configured for Linux.

    .. tab-item:: With Pip

        .. code-block:: shell

            $ git clone https://github.com/tjarkmiener/lklcom.git
            $ cd lklcom
            $ conda create -n lklcom-dev -c conda-forge python=3.12 pip
            $ conda activate lklcom-dev
            $ python -m pip install -e ".[dev]"

        Alternatively, create a virtual environment with ``python -m venv .venv`` and
        ``source .venv/bin/activate`` instead of ``conda``.

.. include:: ../../CONTRIBUTING.rst

Core Dependencies
=================

* ``python>=3.12``
* ``matplotlib``
* ``numpy``
* ``pandas``
* ``pyyaml``
* ``scipy``
* ``tables``
