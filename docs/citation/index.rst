.. _citation:

**********************
Publication & Citation
**********************

The Gloryduck Publication
=========================

``lklcom`` (**LikelihoodCombiner**) was developed within the **Gloryduck** project to perform the global joint likelihood combination presented in:

* *Combined dark matter search towards dwarf spheroidal galaxies with Fermi-LAT, HAWC, H.E.S.S., MAGIC, and VERITAS*, *Journal of Cosmology and Astroparticle Physics* (**JCAP**), **2026** (03) 035 (`DOI: 10.1088/1475-7516/2026/03/035 <https://doi.org/10.1088/1475-7516/2026/03/035>`__, `arXiv:2508.20229 <https://arxiv.org/abs/2508.20229>`__).

Dwarf spheroidal galaxies (dSphs) are prime targets for indirect dark matter searches in gamma rays owing to their high dark matter content and low astrophysical background. In the Gloryduck study, observations of dSphs from five gamma-ray observatories—the space-borne *Fermi*-LAT telescope, the ground-based imaging atmospheric Cherenkov telescope arrays H.E.S.S., MAGIC, and VERITAS, and the HAWC water Cherenkov detector—were analyzed under a common statistical framework and combined with ``lklcom`` via a global joint likelihood analysis. This five-instrument combination improves the 95% confidence level upper limits on the velocity-weighted dark matter self-annihilation cross section :math:`\langle \sigma v \rangle` by up to a factor of 2–3 compared to individual instruments across dark matter particle masses from 5 GeV to 100 TeV.


Citation
========

Citing the JCAP Paper
---------------------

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

Citing the Software
-------------------

If ``lklcom`` is used in your studies, please also cite the **software archive on Zenodo** using the concept DOI `10.5281/zenodo.3666281 <https://doi.org/10.5281/zenodo.3666281>`__ (which always resolves to the latest release), or cite the version-specific DOI from `all Zenodo versions <https://zenodo.org/search?q=parent.id:3666281&sort=version&f=allversions:true>`__ for exact reproducibility:

.. code-block:: bibtex

   @software{lklcom_software,
     author    = {Miener, Tjark and Nieto, Daniel},
     title     = {{LklCom: Combining likelihoods from different experiments.}},
     year      = {2021},
     publisher = {Zenodo},
     doi       = {10.5281/zenodo.3666281},
     url       = {https://doi.org/10.5281/zenodo.3666281},
   }


.. _authors-and-maintainers:

Authors and Maintainers
=======================

``lklcom`` is primarily developed and maintained by **Tjark Miener**, currently a European MOMENTUM postdoctoral researcher at `Instituto de Astrofísica de Andalucía (IAA-CSIC) <https://www.iaa.csic.es>`__ (originally initiated with `Daniel Nieto <https://orcid.org/0000-0003-3343-0755>`__ at Universidad Complutense de Madrid). Feedback, suggestions, issue reports, and contributions—as well as technical or scientific collaborations aimed at improving the package and its applications—are very welcome.

.. admonition:: Tjark Miener
   :class: note

   .. container:: text-center

      |email| |orcid| |github| |linkedin|

.. |email| image:: https://img.shields.io/badge/Email-tmiener%40iaa.csic.es-D14836?style=flat-square&logo=minutemailer&logoColor=white
   :target: mailto:tmiener@iaa.csic.es
   :alt: Email
   :class: dark-light

.. |orcid| image:: https://img.shields.io/badge/ORCID-0000--0003--1821--7964-a6ce39?style=flat-square&logo=orcid&logoColor=white
   :target: https://orcid.org/0000-0003-1821-7964
   :alt: ORCID
   :class: dark-light

.. |github| image:: https://img.shields.io/badge/GitHub-tjarkmiener-181717?style=flat-square&logo=github&logoColor=white
   :target: https://github.com/tjarkmiener
   :alt: GitHub
   :class: dark-light

.. |linkedin| image:: https://img.shields.io/badge/LinkedIn-Tjark_Miener-0A66C2?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0id2hpdGUiPjxwYXRoIGQ9Ik0xOSAzYTIgMiAwIDAgMSAyIDJ2MTRhMiAyIDAgMCAxLTIgMkg1YTIgMiAwIDAgMS0yLTJWNWEyIDIgMCAwIDEgMi0yaDE0bS0uNSAxNS41di01LjNhMy4yNiAzLjI2IDAgMCAwLTMuMjYtMy4yNmMtLjg1IDAtMS44NC41Mi0yLjI4IDEuM3YtMS4xMWgtMi43OXY4LjM3aDIuNzl2LTQuOTNjMC0uNzcuNjItMS40IDEuMzktMS40YTEuNCAxLjQgMCAwIDEgMS40IDEuNHY0LjkzaDIuNzVNNi44OCA4LjU2YTEuNjggMS42OCAwIDAgMCAxLjY4LTEuNjhjMC0uOTMtLjc1LTEuNjktMS42OC0xLjY5YTEuNjkgMS42OSAwIDAgMC0xLjY5IDEuNjljMCAuOTMuNzYgMS42OCAxLjY5IDEuNjhtMS4zOSA5Ljk0di04LjM3SDUuNXY4LjM3aDIuNzd6Ii8%2BPC9zdmc%2B
   :target: https://www.linkedin.com/in/tjark-miener-1391482b7/
   :alt: LinkedIn
   :class: dark-light
