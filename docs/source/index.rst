dj-apis-allauth
===============

**Ready-made REST API endpoints for login, registration and account management
in Django**, built on Django REST Framework and django-allauth.

Made for clients that talk to an API: mobile apps, and single page applications
in Flutter, Vue.js, React or Angular.

.. code-block:: console

   $ pip install dj-apis-allauth

.. button-ref:: installation
   :color: primary
   :ref-type: doc

   Get started

.. grid:: 1 2 2 2
   :gutter: 3
   :margin: 4 4 0 0

   .. grid-item-card:: Accounts
      :link: endpoints
      :link-type: doc

      Login, logout, registration, user details, and changing or resetting a
      password.

   .. grid-item-card:: Tokens or JWT
      :link: jwt
      :link-type: doc

      Use REST Framework's tokens, or JSON Web Tokens with optional HTTP-only
      cookies.

   .. grid-item-card:: Social login
      :link: social
      :link-type: doc

      Sign in with Google, Facebook, and the other providers django-allauth
      supports.

   .. grid-item-card:: Customizable
      :link: settings
      :link-type: doc

      Replace any serializer with your own, and tune the behaviour with
      settings.

Requirements
------------

- Python 3.12 or later
- Django 5.2 or later
- django-allauth 65.11.2 or later

Upgrading from 2.0? Read the :doc:`changelog` first: 3.0 enforces mandatory
e-mail verification at login, which 2.0 ignored.

Getting help
------------

Report bugs and suggest features on
`GitHub <https://github.com/pclumson/dj-apis-allauth/issues>`_. Pull requests
are welcome.

.. toctree::
   :hidden:
   :caption: Guide

   installation
   endpoints
   jwt
   social

.. toctree::
   :hidden:
   :caption: Reference

   settings
   changelog

.. toctree::
   :hidden:
   :caption: Links

   GitHub <https://github.com/pclumson/dj-apis-allauth>
   PyPI <https://pypi.org/project/dj-apis-allauth/>
