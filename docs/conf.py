# Configuration file for the Sphinx documentation builder.

import datetime
import os
import subprocess
import sys
import tomllib
from importlib.metadata import version as get_version
from pathlib import Path

from sphinx_gallery.sorting import ExplicitOrder

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

# -- Project information -----------------------------------------------------

pyproject_path = Path(__file__).resolve().parents[1] / "pyproject.toml"
pyproject = tomllib.loads(pyproject_path.read_text())
project = pyproject["project"]["name"]
author = pyproject["project"]["authors"][0]["name"]
copyright = "{}.  Last updated {}".format(
    author, datetime.datetime.now().strftime("%d %b %Y %H:%M")
)

version = get_version(project)
release = version


def _release_date():
    """Date of the documented commit: the release day for tagged builds."""
    try:
        return subprocess.run(
            ["git", "log", "-1", "--format=%cs"],
            cwd=Path(__file__).resolve().parent,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


today = _release_date() if os.getenv("LKLCOM_DOCS_VERSION", "main") != "main" else ""

# -- General configuration ---------------------------------------------------

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.coverage",
    "sphinx.ext.mathjax",
    "sphinx.ext.githubpages",
    "sphinx.ext.napoleon",
    "sphinx_changelog",
    "sphinx_design",
    "sphinx_gallery.gen_gallery",
]

sphinx_gallery_conf = {
    "examples_dirs": "../examples/tutorials",
    "gallery_dirs": "user-guide/auto_tutorials",
    "filename_pattern": r"basic_usage\.py$",
    "within_subsection_order": ExplicitOrder(
        [
            "basic_usage.py",
            "*",
        ]
    ),
    "plot_gallery": True,
    "default_thumb_file": str(
        Path(__file__).resolve().parents[1]
        / "images"
        / "Gloryduck_logo_transparent.png"
    ),
    "abort_on_example_error": True,
}

autoclass_content = "both"
exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
    "changes",
    "user-guide/tutorials.rst",
]

# -- Options for HTML output -------------------------------------------------

html_favicon = "../images/Gloryduck_favicon.ico"
html_logo = "../images/Gloryduck_logo_transparent.png"
html_theme = "pydata_sphinx_theme"

version_match = os.getenv("LKLCOM_DOCS_VERSION", "main")
version_switcher_url = "https://tjarkmiener.github.io/lklcom/_static/switcher.json"

html_theme_options = {
    "navbar_start": ["navbar-logo", "version-switcher"],
    "navbar_center": ["navbar-nav"],
    "navbar_end": ["theme-switcher", "navbar-icon-links"],
    "switcher": {
        "json_url": version_switcher_url,
        "version_match": version_match,
    },
    "icon_links_label": "Quick Links",
    "icon_links": [
        {
            "name": "GitHub",
            "url": "https://github.com/tjarkmiener/lklcom",
            "icon": "fab fa-github",
        },
        {
            "name": "PyPI",
            "url": "https://pypi.org/project/lklcom/",
            "icon": "fab fa-python",
        },
        {
            "name": "Zenodo",
            "url": "https://doi.org/10.5281/zenodo.3666281",
            "icon": "_static/zenodo-icon-grey.ico",
            "type": "local",
        },
        {
            "name": "Paper",
            "url": "https://doi.org/10.1088/1475-7516/2026/03/035",
            "icon": "fas fa-file-lines",
        },
    ],
}

html_static_path = ["_static"]
html_css_files = ["lklcom.css", "zenodo-icon.css"]
html_context = {"default_mode": "dark"}
html_sidebars = {
    "changelog": [],
    "citation/*": [],
    "developer-guide/*": [],
}
