# Configuration file for the Sphinx documentation builder.

import tomllib
from pathlib import Path

# -- Project information

project = 'dj-apis-allauth'
copyright = '2025, pclumson'
author = 'Prince Clumson-Eklu'

with open(Path(__file__).parents[2] / 'pyproject.toml', 'rb') as f:
    release = version = tomllib.load(f)['project']['version']

# -- General configuration

extensions = [
    'myst_parser',
    'sphinx.ext.intersphinx',
    'sphinx_copybutton',
    'sphinx_design',
]

intersphinx_mapping = {
    'python': ('https://docs.python.org/3/', None),
}

# Don't copy the prompt along with shell commands
copybutton_prompt_text = '$ '

# -- Options for HTML output

html_theme = 'furo'
# Copied as is: redirects from pages that have moved
html_extra_path = ['_extra']
html_title = f'{project} {version}'
html_theme_options = {
    'source_repository': 'https://github.com/pclumson/dj-apis-allauth/',
    'source_branch': 'main',
    'source_directory': 'docs/source/',
}

# -- Options for EPUB output
epub_show_urls = 'footnote'
