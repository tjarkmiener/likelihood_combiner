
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
* Documentation : https://tjarkmiener.github.io/lklcom
* Paper : S. Abdollahi et al. `JCAP03(2026)035 <https://doi.org/10.1088/1475-7516/2026/03/035>`__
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

Data conversion & merging tools
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Additional command-line utilities are provided for merging cluster outputs and converting between ``gLike`` text (``.txt``) files and ``lklcom`` HDF5 format (pass ``--help`` to any command for options):

* ``lklcom-merge-cluster-results``: merge single-simulation HDF5 outputs from cluster runs.
* ``lklcom-convert-txt-to-hdf5``: convert ``gLike`` text (``.txt``) files into an ``lklcom`` HDF5 file.
* ``lklcom-convert-hdf5-to-txt``: export an ``lklcom`` HDF5 file to ``gLike`` text (``.txt``) files.
* ``lklcom-convert-txt-limits-to-hdf5``: convert ``gLike`` upper-limit text (``.txt``) files into an ``lklcom`` results HDF5 file.
* ``lklcom-reduce-gloryduck-files``: reduce and/or shift GloryDuck text (``.txt``) files.

Mock data
^^^^^^^^^

The data you can find in the LikelihoodCombiner, where produced with `gLike <https://github.com/javierrico/gLike/>`_ using the `mock data <https://github.com/javierrico/gLike/tree/master/data>`_. These txt files **don't** correspond to IACT observations of Segue 1 or Ursa Major II and are only included for testing the code framework.

Citation
--------

If you use ``lklcom`` or results from the Gloryduck project in your research, **please cite the Gloryduck JCAP paper** (`10.1088/1475-7516/2026/03/035 <https://doi.org/10.1088/1475-7516/2026/03/035>`__). You can download the official IOP BibTeX entry directly (`IOPEXPORT_BIB_GLORYDUCK.bib <https://raw.githubusercontent.com/tjarkmiener/lklcom/main/IOPEXPORT_BIB_GLORYDUCK.bib>`__):

|download-bib|

.. code-block:: bibtex

   @article{Abdollahi_2026,
       doi = {10.1088/1475-7516/2026/03/035},
       url = {https://doi.org/10.1088/1475-7516/2026/03/035},
       year = {2026},
       month = {mar},
       publisher = {IOP Publishing},
       volume = {2026},
       number = {03},
       pages = {035},
       author = {Abdollahi, S. and Baldini, L. and Bellazzini, R. and Berenji, B. and Bissaldi, E. and
           Bonino, R. and Bruel, P. and Buson, S. and Charles, E. and Chen, A.W. and Ciprini, S. and
           Crnogorcevic, M. and Cuoco, A. and D'Ammando, F. and de Angelis, A. and Di Mauro, M. and
           Di Lalla, N. and Di Venere, L. and Domínguez, A. and Fegan, S.J. and Fiori, A. and Fusco, P. and
           Gammaldi, V. and Gargano, F. and Gasparrini, D. and Giacchino, F. and Giglietto, N. and
           Giliberti, M. and Giordano, F. and Giroletti, M. and Grenier, I.A. and Guiriec, S. and
           Gustafsson, M. and Hays, E. and Hewitt, J.W. and Horan, D. and Katagiri, H. and Kuss, M. and
           Li, J. and Longo, F. and Loparco, F. and Lorusso, L. and Martí-Devesa, G. and
           Mazziotta, M.N. and McEnery, J.E. and Mereu, I. and Meyer, M. and Michelson, P.F. and
           Mirabal, N. and Mitthumsiri, W. and Mizuno, T. and Morselli, A. and Moskalenko, I.V. and
           Negro, M. and Omodei, N. and Orienti, M. and Orlando, E. and Panzarini, G. and Persic, M. and
           Pesce-Rollins, M. and Pillera, R. and Porter, T.A. and Principe, G. and Rainò, S. and
           Rando, R. and Razzano, M. and Reimer, O. and Sánchez-Conde, M. and Saz Parkinson, P.M. and
           Serini, D. and Suson, D.J. and Torres, D.F. and Zaharijas, G. and Albert, A. and Alfaro, R. and
           Alvarez, C. and Arteaga-Velázquez, J.C. and Avila Rojas, D. and Ayala Solares, H.A. and
           Babu, R. and Belmont-Moreno, E. and Caballero-Mora, K.S. and Capistrán, T. and
           Carramiñana, A. and Casanova, S. and Chaparro-Amaro, O. and Cotti, U. and Cotzomi, J. and
           Coutiño de León, S. and de la Fuente, E. and Diaz Hernandez, R. and Dingus, B.L. and
           DuVernois, M.A. and Durocher, M. and Díaz-Vélez, J.C. and Engel, K. and Espinoza, C. and
           Fan, K.L. and Fraija, N. and García-González, J.A. and Garfias, F. and González, M.M. and
           Goodman, J.A. and Harding, J.P. and Hernandez, S. and Herzog, I. and Hinton, J. and
           Huang, D. and Hueyotl-Zahuantitla, F. and Hüntemeyer, P. and Iriarte, A. and Joshi, V. and
           Kaufmann, S. and Kieda, D. and Kunde, G.J. and Lara, A. and Lee, J. and León Vargas, H. and
           Linnemann, J.T. and Longinotti, A.L. and Luis-Raya, G. and Lundeen, J. and Malone, K. and
           Martinez, O. and Martínez-Castro, J. and Martínez-Huerta, H. and Matthews, J.A. and
           Miranda-Romagnoli, P. and Morales-Soto, J.A. and Moreno, E. and Mostafá, M. and
           Nayerhoda, A. and Nellen, L. and Nisa, M.U. and Noriega-Papaqui, R. and Olivera-Nieto, L. and
           Omodei, N. and Peisker, A. and Pérez Araujo, Y. and Pérez-Pérez, E.G. and Rho, C.D. and
           Rosa-González, D. and Salazar, H. and Salazar-Gallegos, D. and Sandoval, A. and
           Schneider, M. and Serna-Franco, J. and Smith, A.J. and Son, Y. and Springer, R.W. and
           Tibolla, O. and Tollefson, K. and Torres, I. and Torres-Escobedo, R. and Turner, R. and
           Ureña-Mena, F. and Varela, E. and Villaseñor, L. and Wang, X. and Watson, I.J. and
           Whitaker, K. and Willox, E. and Yu, S. and Yun-Cárcamo, S. and Zhou, H. and Aharonian, F. and
           Ait Benkhali, F. and Armand, C. and Aschersleben, J. and Backes, M. and Barbosa Martins, V. and
           Batzofin, R. and Becherini, Y. and Berge, D. and Bi, B. and Böttcher, M. and Boisson, C. and
           Bolmont, J. and de Bony de Lavergne, M. and Borowska, J. and Bouyahiaoui, M. and
           Bradascio, F. and Breuhaus, M. and Brun, F. and Bruno, B. and Bulik, T. and
           Burger-Scheidlin, C. and Caroff, S. and Casanova, S. and Cecil, R. and Celic, J. and
           Cerruti, M. and Chand, T. and Chandra, S. and Chen, A. and Chibueze, J. and Chibueze, O. and
           Cotter, G. and Dai, S. and Damascene Mbarubucyeye, J. and Dmytriiev, A. and Doroshenko, V. and
           Ernenwein, J.-P. and Fichet de Clairfontaine, G. and Filipovic, M. and Fontaine, G. and
           Füßling, M. and Funk, S. and Gabici, S. and Ghafourizadeh, S. and Giavitto, G. and
           Glawion, D. and Glicenstein, J.F. and Grolleron, G. and Haerer, L. and Hinton, J.A. and
           Hofmann, W. and Holch, T.L. and Holler, M. and Horns, D. and Jamrozy, M. and Jankowsky, F. and
           Jardin-Blicq, A. and Joshi, V. and Jung-Richardt, I. and Kasai, E. and Katarzyński, K. and
           Khatoon, R. and Khélifi, B. and Kluźniak, W. and Komin, Nu. and Kostunin, D. and Lang, R.G. and
           Le Stum, S. and Leitl, F. and Lemière, A. and Lemoine-Goumard, M. and Lenain, J.-P. and
           Leuschner, F. and Lohse, T. and Luashvili, A. and Lypova, I. and Mackey, J. and Malyshev, D. and
           Malyshev, D. and Marandon, V. and Marchegiani, P. and Marx, R. and Meyer, M. and
           Mitchell, A. and Moderski, R. and Montanari, A. and Moulin, E. and Nakashima, K. and
           de Naurois, M. and Niemiec, J. and Priyana Noel, A. and Oakes, L. and O'Brien, P. and
           Ohm, S. and Olivera-Nieto, L. and de Ona Wilhelmi, E. and Ostrowski, M. and Panny, S. and
           Panter, M. and Parsons, R.D. and Poireau, V. and Prokhorov, D.A. and Pühlhofer, G. and
           Quirrenbach, A. and Reichherzer, P. and Reimer, A. and Reimer, O. and Rieger, F. and
           Rinchiuso, L. and Rowell, G. and Rudak, B. and Sahakian, V. and Sailer, S. and
           Santangelo, A. and Sasaki, M. and Schäfer, J. and Schwanke, U. and Shapopi, J.N.S. and
           Sol, H. and Specovius, A. and Spencer, S. and Stawarz, Ł. and Steenkamp, R. and
           Steinmassl, S. and Steppa, C. and Sushch, I. and Suzuki, H. and Takahashi, T. and Tanaka, T. and
           Tavernier, T. and Taylor, A.M. and Terrier, R. and Thorpe-Morgan, C. and van Eldik, C. and
           Vecchi, M. and Veh, J. and Venter, C. and Vink, J. and Wach, T. and Wagner, S.J. and
           Wierzcholska, A. and Wong, Yu Wun and Zacharias, M. and Zargaryan, D. and Zdziarski, A.A. and
           Zech, A. and Zouari, S. and Żywucka, N. and Abe, H. and Abe, S. and Acciari, V.A. and
           Agudo, I. and Aniello, T. and Ansoldi, S. and Antonelli, L.A. and Arbet Engels, A. and
           Arcaro, C. and Artero, M. and Asano, K. and Baack, D. and Babić, A. and Baquero, A. and
           Barres de Almeida, U. and Barrio, J.A. and Batković, I. and Baxter, J. and
           Becerra González, J. and Bednarek, W. and Bernardini, E. and Bernardos, M. and Bernete, J. and
           Berti, A. and Bigongiari, C. and Biland, A. and Blanch, O. and Bonnoli, G. and Bošnjak, Ž. and
           Burelli, I. and Busetto, G. and Campoy Ordaz, A. and Carosi, A. and Carosi, R. and
           Carretero-Castrillo, M. and Castro-Tirado, A.J. and Ceribella, G. and Chai, Y. and
           Cifuentes, A. and Cikota, S. and Colombo, E. and Contreras, J.L. and Cortina, J. and
           Covino, S. and D'Amico, G. and D'Elia, V. and Da Vela, P. and Dazzi, F. and De Angelis, A. and
           De Lotto, B. and Del Popolo, A. and Delfino, M. and Delgado, J. and Delgado Mendez, C. and
           Depaoli, D. and Di Pierro, F. and Di Venere, L. and Dominis Prester, D. and Donini, A. and
           Dorner, D. and Doro, M. and Elsaesser, D. and Emery, G. and Escudero, J. and Fariña, L. and
           Fattorini, A. and Foffano, L. and Font, L. and Fröse, S. and Fukami, S. and Fukazawa, Y. and
           García López, R.J. and Garczarczyk, M. and Gasparyan, S. and Gaug, M. and
           Giesbrecht Paiva, J.G. and Giglietto, N. and Giordano, F. and Gliwny, P. and Godinović, N. and
           Grau, R. and Green, D. and Green, J.G. and Hadasch, D. and Hahn, A. and Hassan, T. and
           Heckmann, L. and Herrera, J. and Hrupec, D. and Hütten, M. and Imazawa, R. and Inada, T. and
           Iotov, R. and Ishio, K. and Jiménez Martínez, I. and Jormanainen, J. and Kerszberg, D. and
           Kluge, G.W. and Kobayashi, Y. and Kouch, P.M. and Kubo, H. and Kushida, J. and
           Láinez Lezáun, M. and Lamastra, A. and Leone, F. and Lindfors, E. and Lombardi, S. and
           Longo, F. and López-Coto, R. and López-Moya, M. and López-Oramas, A. and Loporchio, S. and
           Lorini, A. and Machado de Oliveira Fraga, B. and Majumdar, P. and Makariev, M. and
           Maneva, G. and Mang, N. and Manganaro, M. and Mangano, S. and Mannheim, K. and Mariotti, M. and
           Martínez, M. and Mas-Aguilar, A. and Mazin, D. and Menchiari, S. and Mender, S. and
           Miceli, D. and Miener, T. and Miranda, J.M. and Mirzoyan, R. and Molero González, M. and
           Molina, E. and Mondal, H.A. and Moralejo, A. and Morcuende, D. and Nanci, C. and
           Neustroev, V. and Nievas Rosillo, M. and Nigro, C. and Nilsson, K. and Nishijima, K. and
           Njoh Ekoume, T. and Noda, K. and Nozaki, S. and Ohtani, Y. and Okumura, A. and
           Otero-Santos, J. and Paiano, S. and Palatiello, M. and Paneque, D. and Paoletti, R. and
           Paredes, J.M. and Pavletić, L. and Persic, M. and Pihet, M. and Pirola, G. and Podobnik, F. and
           Prada Moroni, P.G. and Prandini, E. and Principe, G. and Priyadarshi, C. and Rhode, W. and
           Ribó, M. and Rico, J. and Righi, C. and Sahakyan, N. and Saito, T. and Satalecka, K. and
           Saturni, F.G. and Schleicher, B. and Schmidt, K. and Schmuckermaier, F. and Schubert, J.L. and
           Schweizer, T. and Sciaccaluga, A. and Sitarek, J. and Sliusar, V. and Sobczynska, D. and
           Spolon, A. and Stamerra, A. and Strišković, J. and Strom, D. and Strzys, M. and Suda, Y. and
           Suutarinen, S. and Tajima, H. and Takahashi, M. and Takeishi, R. and Tavecchio, F. and
           Temnikov, P. and Terauchi, K. and Terzić, T. and Teshima, M. and Tosti, L. and Truzzi, S. and
           Tutone, A. and Ubach, S. and van Scherpenberg, J. and Vazquez Acosta, M. and Ventura, S. and
           Verguilov, V. and Viale, I. and Vigorito, C.F. and Vitale, V. and Vovk, I. and Walter, R. and
           Will, M. and Wunderlich, C. and Yamamoto, T. and Acharyya, A. and Adams, C.B. and Archer, A. and
           Bangale, P. and Bartkoske, J.T. and Batista, P. and Benbow, W. and Buckley, J.H. and
           Chen, Y. and Christiansen, J.L. and Chromey, A.J. and Errando, M. and Escobar Godoy, M. and
           Falcone, A. and Feldman, S. and Feng, Q. and Finley, J.P. and Foote, G.M. and Fortson, L. and
           Furniss, A. and Gallagher, G. and Giuri, C. and Hanlon, W. and Hervet, O. and Hinrichs, C.E. and
           Hoang, J. and Holder, J. and Hughes, Z. and Humensky, T.B. and Jin, W. and Johnson, M.N. and
           Kaaret, P. and Kertzman, M. and Kherlakian, M. and Kieda, D. and Kleiner, T.K. and
           Korzoun, N. and Krennrich, F. and Kumar, S. and Lundy, M. and Maier, G. and McGrath, C.E. and
           Millard, M.J. and Millis, J. and Mooney, C.L. and Moriarty, P. and Mukherjee, R. and
           Nieto, D. and O'Brien, S. and Ong, R.A. and Pohl, M. and Pueschel, E. and Quinn, J. and
           Rabinowitz, P.L. and Ragan, K. and Reynolds, P.T. and Ribeiro, D. and Roache, E. and
           Ryan, J.L. and Sadeh, I. and Saha, L. and Santander, M. and Sembroski, G.H. and Shang, R. and
           Splettstoesser, M. and Tak, D. and Talluri, A.K. and Tucci, J.V. and Vassiliev, V.V. and
           Weinstein, A. and Williams, D.A. and Wong, S.L. and The Fermi-LAT collaboration and
           The HAWC collaboration and The H.E.S.S. collaboration and The MAGIC collaboration and
           The VERITAS collaboration},
       title = {Combined dark matter search towards dwarf spheroidal galaxies with Fermi-LAT, HAWC, H.E.S.S., MAGIC, and VERITAS},
       journal = {Journal of Cosmology and Astroparticle Physics}
   }

If ``lklcom`` is used in your studies, please also cite the **Zenodo software archive** (`10.5281/zenodo.3666281 <https://doi.org/10.5281/zenodo.3666281>`__). You can download the Zenodo BibTeX entry directly (`ZENODOEXPORT_BIB_LKLCOM.bib <https://raw.githubusercontent.com/tjarkmiener/lklcom/main/ZENODOEXPORT_BIB_LKLCOM.bib>`__):

|download-lklcom-bib|

.. code-block:: bibtex

   @software{lklcom_software,
       author = {Miener, Tjark and Nieto, Daniel},
       title = {{LklCom: Combining likelihoods from different experiments.}},
       month = {mar},
       year = {2021},
       publisher = {Zenodo},
       doi = {10.5281/zenodo.3666281},
       url = {https://doi.org/10.5281/zenodo.3666281}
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


.. |download-bib| image:: https://img.shields.io/badge/Download_BibTeX-IOPEXPORT__BIB__GLORYDUCK.bib-007EC6?style=flat-square&logo=latex&logoColor=white
   :target: https://raw.githubusercontent.com/tjarkmiener/lklcom/main/IOPEXPORT_BIB_GLORYDUCK.bib
   :alt: Download Gloryduck JCAP BibTeX

.. |download-lklcom-bib| image:: https://img.shields.io/badge/Download_BibTeX-ZENODOEXPORT__BIB__LKLCOM.bib-007EC6?style=flat-square&logo=latex&logoColor=white
   :target: https://raw.githubusercontent.com/tjarkmiener/lklcom/main/ZENODOEXPORT_BIB_LKLCOM.bib
   :alt: Download LklCom Zenodo BibTeX
