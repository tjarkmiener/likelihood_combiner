.. _user-guide:

**********
User Guide
**********

.. currentmodule:: lklcom


Getting Started for Users
-------------------------

.. warning::

   The following guide is for *users*. If you want to contribute to
   ``lklcom`` as a developer, see :ref:`dev-guide`.


Installation for Users
======================

Anaconda packaging is not supported anymore; please install ``lklcom`` from `PyPI <https://pypi.org/project/lklcom/>`__ using `Pixi <https://pixi.sh/>`__ or ``pip``.

.. tab-set::

    .. tab-item:: With Pixi

        Inside an existing `Pixi <https://pixi.sh/>`__ project, add the released ``lklcom`` package:

        .. code-block:: shell

            $ pixi add --pypi lklcom

    .. tab-item:: With Pip

        Create and activate a fresh conda environment (or ``python -m venv``) and install ``lklcom`` from PyPI:

        .. code-block:: shell

            $ conda create -n lklcom -c conda-forge python=3.12 pip
            $ conda activate lklcom
            $ pip install lklcom

To remove a conda environment in which ``lklcom`` is installed:

.. code-block:: shell

    $ conda remove --name lklcom --all


Basic Package Usage
===================

Run ``lklcom`` from the command line using either the local multiprocessing script or the cluster runner:

.. code-block:: shell

    # Launch the local script on a Linux machine
    $ lklcom-run-local example_config.yml --input your_input --output your_output

    # Or run the cluster script for a specific channel and simulation
    $ lklcom-run-cluster your_config.yml --input your_input --output your_output --channel your_channel --simulation your_number_of_simulation

Data Conversion & Merging Tools
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Additional command-line utilities are provided for merging cluster outputs and converting between ``gLike`` text (``.txt``) files and ``lklcom`` HDF5 format (pass ``--help`` to any command for options):

* ``lklcom-merge-cluster-results``: merge single-simulation HDF5 outputs from cluster runs.
* ``lklcom-convert-txt-to-hdf5``: convert ``gLike`` text (``.txt``) files into an ``lklcom`` HDF5 file.
* ``lklcom-convert-hdf5-to-txt``: export an ``lklcom`` HDF5 file to ``gLike`` text (``.txt``) files.
* ``lklcom-convert-txt-limits-to-hdf5``: convert ``gLike`` upper-limit text (``.txt``) files into an ``lklcom`` results HDF5 file.
* ``lklcom-reduce-gloryduck-files``: reduce and/or shift GloryDuck text (``.txt``) files.

Mock Data
^^^^^^^^^

The mock data included in the repository were produced with `gLike <https://github.com/javierrico/gLike/>`_ using its `example mock data <https://github.com/javierrico/gLike/tree/master/data>`_. These files **do not** correspond to IACT observations of Segue 1 or Ursa Major II and are provided solely for testing the framework.

For a step-by-step walkthrough of J-factor handling, likelihood readers, stacked analysis, and upper-limit plotting, see the :doc:`LklCom tutorials <auto_tutorials/index>`.

.. toctree::
   :hidden:

   auto_tutorials/index
