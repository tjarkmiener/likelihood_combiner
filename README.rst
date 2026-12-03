
LlkCom: Combining likelihoods from different experiments.
=========================================================


.. image:: https://zenodo.org/badge/DOI/10.5281/zenodo.3666281.svg
   :target: https://doi.org/10.5281/zenodo.3666281
   :alt: DOI

.. image:: https://img.shields.io/badge/JCAP-10.1088%2F1475--7516%2F2026%2F03%2F035-blue
   :target: https://doi.org/10.1088/1475-7516/2026/03/035
   :alt: JCAP Paper

.. image:: https://github.com/tjarkmiener/lklcom/actions/workflows/ci.yml/badge.svg
   :target: https://github.com/tjarkmiener/lklcom/actions/workflows/ci.yml
   :alt: Continuous Integration

.. image:: https://anaconda.org/tmiener/likelihood_combiner/badges/installer/conda.svg
   :target: https://anaconda.org/tmiener/likelihood_combiner
   :alt: Anaconda-Server Badge

.. image:: https://img.shields.io/pypi/v/lklcom
    :target: https://pypi.org/project/lklcom/
    :alt: Latest Release

.. image:: https://anaconda.org/tmiener/likelihood_combiner/badges/license.svg
   :target: https://anaconda.org/tmiener/likelihood_combiner
   :alt: Anaconda-Server Badge

.. figure:: https://github.com/tjarkmiener/lklcom/raw/main/images/Gloryduck_logo_transparent.svg
   :alt: Gloryduck logo


**LikelihoodCombiner** is a package under active development to combine likelihoods from different experiments. The main target of this package is the **Gloryduck** project. This project joint analysis of gamma-ray data from `\ *Fermi*\ -LAT <https://glast.sites.stanford.edu/>`_\ , `HAWC <https://www.hawc-observatory.org/>`_\ , `H.E.S.S. <https://www.mpi-hd.mpg.de/hfm/HESS/>`_\ , `MAGIC <https://magic.mpp.mpg.de/>`_ and `VERITAS <https://veritas.sao.arizona.edu/>`_ to search for gamma-ray signals from dark matter annihilation in dwarf satellite galaxies.

----


* Code : https://github.com/tjarkmiener/lklcom
* Documentation : https://tjarkmiener.github.io/lklcom/
* Paper : https://doi.org/10.1088/1475-7516/2026/03/035
* Author contact: Tjark Miener - tmiener@iaa.csic.es
* License: GPL-3.0

----

Installation
------------

See the `installation documentation <https://tjarkmiener.github.io/lklcom/user-guide/index.html#installation-for-users>`_ for full details.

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

   git clone https://github.com/tjarkmiener/lklcom.git
   cd lklcom
   pixi install -e dev
   pixi run -e dev test

With ``pip``:

.. code-block:: bash

   git clone https://github.com/tjarkmiener/lklcom.git
   cd lklcom
   conda create -n lklcom-dev -c conda-forge python=3.12 pip
   conda activate lklcom-dev
   pip install -e ".[dev]"

To clean up, run ``pixi clean`` or ``conda remove --name lklcom --all``.

Run the Combiner
----------------

Run LikelihoodCombiner from the command line:

.. code-block:: bash

   # You can launch the lklcom-run-local script, if you are running on a Linux machine
   lklcom-run-local example_config.yml --input your_input --output your_output
   # or you can run the cluster script with a specific channel and simulation 
   lklcom-run-cluster your_config.yml --input your_input --output your_output --channel your_channel --simulation your_number_of_simulation

Mock data
^^^^^^^^^

The data you can find in the LikelihoodCombiner, where produced with `gLike <https://github.com/javierrico/gLike/>`_ using the `mock data <https://github.com/javierrico/gLike/tree/master/data>`_. These txt files **don't** correspond to IACT observations of Segue 1 or Ursa Major II and are only included for testing the code framework.

Citation
--------

If you use ``lklcom`` or results from the Gloryduck project in your research, **please cite the Gloryduck JCAP paper** (`10.1088/1475-7516/2026/03/035 <https://doi.org/10.1088/1475-7516/2026/03/035>`__):

.. code-block:: bibtex

   @article{Fermi-LAT:2025gei,
     author        = {Abdollahi, S. and others},
     collaboration = {Fermi-LAT, HAWC, H.E.S.S., MAGIC, VERITAS},
     title         = {{Combined dark matter search towards dwarf spheroidal galaxies with Fermi-LAT, HAWC, H.E.S.S., MAGIC, and VERITAS}},
     journal       = {Journal of Cosmology and Astroparticle Physics},
     publisher     = {IOP Publishing},
     year          = {2026},
     month         = {mar},
     volume        = {2026},
     number        = {03},
     pages         = {035},
     doi           = {10.1088/1475-7516/2026/03/035},
     url           = {https://doi.org/10.1088/1475-7516/2026/03/035},
     eprint        = {2508.20229},
     archivePrefix = {arXiv},
     primaryClass  = {astro-ph.HE},
   }

If ``lklcom`` is used in your studies, please also cite the **Zenodo software archive** (`10.5281/zenodo.3666281 <https://doi.org/10.5281/zenodo.3666281>`__):

.. code-block:: bibtex

   @software{lklcom_software,
     author    = {Miener, Tjark and Nieto, Daniel},
     title     = {{LklCom: Combining likelihoods from different experiments.}},
     year      = {2021},
     publisher = {Zenodo},
     doi       = {10.5281/zenodo.3666281},
     url       = {https://doi.org/10.5281/zenodo.3666281},
   }

Authors and Maintainers
-----------------------

``lklcom`` is primarily developed and maintained by **Tjark Miener**, currently a European MOMENTUM postdoctoral researcher at `Instituto de Astrofísica de Andalucía (IAA-CSIC) <https://www.iaa.csic.es>`__ (originally initiated with `Daniel Nieto <https://orcid.org/0000-0003-3343-0755>`__ at Universidad Complutense de Madrid). Feedback, suggestions, issue reports, and contributions—as well as technical or scientific collaborations aimed at improving the package and its applications—are very welcome.

|email| |orcid| |github| |linkedin|

.. |email| image:: https://img.shields.io/badge/Email-tmiener%40iaa.csic.es-D14836?style=flat-square&logo=minutemailer&logoColor=white
   :target: mailto:tmiener@iaa.csic.es
   :alt: Email

.. |orcid| image:: https://img.shields.io/badge/ORCID-0000--0003--1821--7964-a6ce39?style=flat-square&logo=orcid&logoColor=white
   :target: https://orcid.org/0000-0003-1821-7964
   :alt: ORCID

.. |github| image:: https://img.shields.io/badge/GitHub-tjarkmiener-181717?style=flat-square&logo=github&logoColor=white
   :target: https://github.com/tjarkmiener
   :alt: GitHub

.. |linkedin| image:: https://img.shields.io/badge/LinkedIn-Tjark_Miener-0A66C2?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0id2hpdGUiPjxwYXRoIGQ9Ik0xOSAzYTIgMiAwIDAgMSAyIDJ2MTRhMiAyIDAgMCAxLTIgMkg1YTIgMiAwIDAgMS0yLTJWNWEyIDIgMCAwIDEgMi0yaDE0bS0uNSAxNS41di01LjNhMy4yNiAzLjI2IDAgMCAwLTMuMjYtMy4yNmMtLjg1IDAtMS44NC41Mi0yLjI4IDEuM3YtMS4xMWgtMi43OXY4LjM3aDIuNzl2LTQuOTNjMC0uNzcuNjItMS40IDEuMzktMS40YTEuNCAxLjQgMCAwIDEgMS40IDEuNHY0LjkzaDIuNzVNNi44OCA4LjU2YTEuNjggMS42OCAwIDAgMCAxLjY4LTEuNjhjMC0uOTMtLjc1LTEuNjktMS42OC0xLjY5YTEuNjkgMS42OSAwIDAgMC0xLjY5IDEuNjljMCAuOTMuNzYgMS42OCAxLjY5IDEuNjhtMS4zOSA5Ljk0di04LjM3SDUuNXY4LjM3aDIuNzd6Ii8%2BPC9zdmc%2B
   :target: https://www.linkedin.com/in/tjark-miener-1391482b7/
   :alt: LinkedIn
