
LlkCom: Combining likelihoods from different experiments.
=========================================================


.. image:: https://zenodo.org/badge/DOI/10.5281/zenodo.3666281.svg
   :target: https://doi.org/10.5281/zenodo.3666281
   :alt: DOI

.. image:: https://github.com/TjarkMiener/likelihood_combiner/actions/workflows/ci.yml/badge.svg
   :target: https://github.com/TjarkMiener/likelihood_combiner/actions/workflows/ci.yml
   :alt: Continuous Integration

.. image:: https://readthedocs.org/projects/lklcom/badge/?version=latest
    :target: https://lklcom.readthedocs.io/en/latest/?badge=latest
    :alt: Documentation Status

.. image:: https://anaconda.org/tmiener/likelihood_combiner/badges/installer/conda.svg
   :target: https://anaconda.org/tmiener/likelihood_combiner
   :alt: Anaconda-Server Badge

.. image:: https://img.shields.io/pypi/v/lklcom
    :target: https://pypi.org/project/lklcom/
    :alt: Latest Release

.. image:: https://anaconda.org/tmiener/likelihood_combiner/badges/license.svg
   :target: https://anaconda.org/tmiener/likelihood_combiner
   :alt: Anaconda-Server Badge

.. figure:: https://github.com/TjarkMiener/likelihood_combiner/raw/main/images/Gloryduck_logo_transparent.png
   :alt: Gloryduck logo


**LikelihoodCombiner** is a package under active development to combine likelihoods from different experiments. The main target of this package is the **Gloryduck** project. This project joint analysis of gamma-ray data from `\ *Fermi*\ -LAT <https://glast.sites.stanford.edu/>`_\ , `HAWC <https://www.hawc-observatory.org/>`_\ , `H.E.S.S. <https://www.mpi-hd.mpg.de/hfm/HESS/>`_\ , `MAGIC <https://magic.mpp.mpg.de/>`_ and `VERITAS <https://veritas.sao.arizona.edu/>`_ to search for gamma-ray signals from dark matter annihilation in dwarf satellite galaxies.

----


* Code : https://github.com/TjarkMiener/likelihood_combiner
* Documentation : https://lklcom.readthedocs.io/en/latest/ 
* Author contact: Tjark Miener - tmiener@ucm.es
* License: GPL-3.0

----

Installation
------------

See the `installation documentation <https://lklcom.readthedocs.io/en/latest/installation.html>`_ for full details.

**User Installation**

With `Pixi <https://pixi.sh/>`__:

.. code-block:: bash

   pixi add --pypi lklcom

With ``pip`` (e.g. in a ``conda`` environment or ``venv``):

.. code-block:: bash

   conda create -n lklcom -c conda-forge python=3.12 pip
   conda activate lklcom
   pip install lklcom

**Developer Setup**

With Pixi:

.. code-block:: bash

   git clone https://github.com/TjarkMiener/likelihood_combiner.git
   cd likelihood_combiner
   pixi install -e dev
   pixi run -e dev test

With ``pip``:

.. code-block:: bash

   git clone https://github.com/TjarkMiener/likelihood_combiner.git
   cd likelihood_combiner
   conda create -n lklcom-dev -c conda-forge python=3.12 pip
   conda activate lklcom-dev
   pip install -e ".[dev]"

To clean up, run ``pixi clean`` or ``conda remove --name lklcom --all``.

Run the Combiner
----------------

Run LikelihoodCombiner from the command line:

.. code-block:: bash

   # You can launch the lklcom-local script, if you are running on a Linux machine
   lklcom-local example_config.yml --input your_input --output your_output
   # or you can run the cluster script with a specific channel and simulation 
   lklcom-cluster your_config.yml --input your_input --output your_output --channel your_channel --simulation your_number_of_simulation

Mock data
^^^^^^^^^

The data you can find in the LikelihoodCombiner, where produced with `gLike <https://github.com/javierrico/gLike/>`_ using the `mock data <https://github.com/javierrico/gLike/tree/master/data>`_. These txt files **don't** correspond to IACT observations of Segue 1 or Ursa Major II and are only included for testing the code framework.
