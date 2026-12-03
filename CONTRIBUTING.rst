
Contributing to LklCom
======================

LklCom is open source and welcomes contributions from the community!

Contributing guidelines
-----------------------

In LklCom we follow the "fork-and-pull" Git workflow:


* Fork the repository on GitHub
* Clone the project to your own machine
* Commit your changes to your own branch
* Push your work back up to your fork on GitHub
* Submit a Pull Request so the core developer team can review your changes

Code quality
------------

LklCom uses ``pre-commit`` hooks for whitespace and file checks, spelling
(``codespell``), and ``ruff`` linting and formatting. Install the development
dependencies and set up the hooks in your checkout with:

.. code-block:: console

   pip install -e ".[dev]"
   pre-commit install

(or ``pixi run -e dev pre-commit install`` when using Pixi). The hooks will run
automatically before each commit. To run them manually on all files, use:

.. code-block:: console

   pre-commit run --all-files

Changelog entries
-----------------

Every pull request should include a Towncrier fragment describing its user-facing
changes. See ``docs/changes/README.md`` for the naming conventions and supported
categories. If a change does not warrant a changelog entry, maintainers can apply
the ``no-changelog-needed`` pull request label.

Issues
------

Feel free to submit issues and enhancement requests through our `issues page on GitHub <https://github.com/tjarkmiener/lklcom/issues>`_.

Copyright and License
---------------------

LklCom is licensed under the `GNU General Public License v3.0 <https://opensource.org/licenses/GPL-3.0>`_.

LklCom does require that you make your contributions available under the GNU General Public License v3.0 in order for it be included in the main repository.
