# Configuration file for the Sphinx documentation builder.

import tomllib
from pathlib import Path

# -- Project information

project = 'DJ-APIS-ALLAUTH'
copyright = '2025, pclumson'
author = 'Prince Clumson-Eklu'

with open(Path(__file__).parents[2] / 'pyproject.toml', 'rb') as f:
    release = version = tomllib.load(f)['project']['version']

# -- General configuration

extensions = [
    'sphinx.ext.intersphinx',
]

intersphinx_mapping = {
    'python': ('https://docs.python.org/3/', None),
}

# -- Options for HTML output

html_theme = 'sphinx_rtd_theme'

# -- Options for EPUB output
epub_show_urls = 'footnote'
