from importlib.metadata import PackageNotFoundError, version

__title__ = 'dj-apis-allauth'
__description__ = 'Secure API Endpoints Authentication with Django REST Framework'
__url__ = 'https://github.com/pclumson/dj-apis-allauth'
__author__ = 'Prince Clumson-Eklu'
__license__ = 'MIT'

try:
    # pyproject.toml is the single source of truth for the version.
    __version__ = version('dj-apis-allauth')
except PackageNotFoundError:  # running from a source tree that isn't installed
    __version__ = '0.0.0'
