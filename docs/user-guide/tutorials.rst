.. _lklcom-tutorials:

LklCom tutorials
================

Step-by-step executable examples illustrating the ``lklcom`` workflow on the
Gloryduck mock dataset.

**Tutorial 1** (``basic_usage.py``) walks through built-in and custom J-factor
classes (``GeringerSameth``, ``Bonnivard``, ``Custom``), HDF5 likelihood
reading (``LklCom_hdf5``), stacked dark matter upper-limit calculations
(``combiner`` and ``run_cluster``) with result merging (``merge_to_lklcom``),
parallel execution via ``lklcom-run-local``, and upper-limit and
containment-band plotting (``plotter``).

Inside a repository checkout, the tutorial reads ``input/mock_data.hdf5``
directly; outside a checkout (or when ``LKLCOM_TUTORIAL_DATA_DIR`` is set), it
downloads and caches ``mock_data.hdf5``. You can configure execution with the
following optional environment variables:

* ``LKLCOM_TUTORIAL_DATA_DIR``: directory for cached or downloaded
  ``mock_data.hdf5`` when running outside a repository checkout (defaults to
  ``~/.cache/lklcom/tutorial-data``).
* ``LKLCOM_TUTORIAL_OUTPUT_DIR``: directory where intermediate and merged HDF5
  outputs are written (defaults to ``~/.cache/lklcom/tutorial-output``).
* ``LKLCOM_TUTORIAL_SIMULATIONS``: integer between ``1`` and ``30`` to limit
  the number of mock simulations for faster test runs (defaults to ``30``,
  processing all simulations).

Download the Python or Jupyter ZIP for all examples using the links at the
bottom of this gallery, or download the individual script or notebook on the
tutorial page. Choose how to obtain and run the tutorials:

.. tab-set::

    .. tab-item:: Python ZIP

        Download the Python ZIP for all examples using the link at the bottom
        of this gallery.

        .. code-block:: shell

            $ python -m pip install "lklcom[docs]"
            $ unzip auto_tutorials_python.zip -d lklcom-tutorials
            $ cd lklcom-tutorials
            $ export LKLCOM_TUTORIAL_DATA_DIR=$HOME/.cache/lklcom/tutorial-data     # optional
            $ export LKLCOM_TUTORIAL_OUTPUT_DIR=$HOME/.cache/lklcom/tutorial-output # optional
            $ export LKLCOM_TUTORIAL_SIMULATIONS=5                                  # optional
            $ python basic_usage.py

    .. tab-item:: Jupyter ZIP

        Download the Jupyter ZIP for all examples using the link at the bottom
        of this gallery. Start Jupyter in the extracted directory, then open
        and run ``basic_usage.ipynb``.

        .. code-block:: shell

            $ python -m pip install "lklcom[docs]" notebook
            $ unzip auto_tutorials_jupyter.zip -d lklcom-tutorials
            $ cd lklcom-tutorials
            $ export LKLCOM_TUTORIAL_DATA_DIR=$HOME/.cache/lklcom/tutorial-data     # optional
            $ export LKLCOM_TUTORIAL_OUTPUT_DIR=$HOME/.cache/lklcom/tutorial-output # optional
            $ export LKLCOM_TUTORIAL_SIMULATIONS=5                                  # optional
            $ jupyter notebook

    .. tab-item:: Git Clone

        Alternatively, clone the repository and install its documentation
        dependencies:

        .. code-block:: shell

            $ git clone https://github.com/tjarkmiener/lklcom.git
            $ cd lklcom
            $ python -m pip install -e ".[docs]"
            $ export LKLCOM_TUTORIAL_OUTPUT_DIR=$HOME/.cache/lklcom/tutorial-output # optional
            $ export LKLCOM_TUTORIAL_SIMULATIONS=5                                  # optional
            $ python examples/tutorials/basic_usage.py
