Usage
=====

.. _installation:

Installation
------------

.. code-block:: console

    $ pip install dj-apis-allauth

Add the apps and allauth's middleware to your settings:

.. code-block:: python

    INSTALLED_APPS = [
        ...,
        'django.contrib.sites',
        'allauth',
        'allauth.account',
        'allauth.socialaccount',
        'rest_framework',
        'rest_framework.authtoken',
        'dj_apis_allauth',
    ]

    MIDDLEWARE = [
        ...,
        'allauth.account.middleware.AccountMiddleware',
    ]

    SITE_ID = 1

And the URLs:

.. code-block:: python

    from django.urls import include, path
    from django.views.generic import TemplateView

    urlpatterns = [
        path('auth/', include('dj_apis_allauth.urls')),
        path('auth/registration/', include('dj_apis_allauth.registration.urls')),
        path(
            'password-reset/<uidb64>/<token>/',
            TemplateView.as_view(template_name='password_reset_confirm.html'),
            name='password_reset_confirm',
        ),
    ]

``password_reset_confirm`` is the page which the password reset e-mail links to.
It should POST the uid, token and new password to ``password/reset/confirm/``.

Endpoints
---------

.. list-table::
   :header-rows: 1

   * - Endpoint
     - Accepts
   * - ``login/``
     - username, password
   * - ``jwt_login/``
     - username and/or email, password
   * - ``logout/``
     - nothing
   * - ``register/``
     - username, email, password
   * - ``user/``
     - GET, PUT and PATCH
   * - ``password/change/``
     - new_password1, new_password2
   * - ``password/reset/``
     - email
   * - ``password/reset/confirm/``
     - uid, token, new_password1, new_password2
   * - ``token/verify/``
     - token (only if ``USE_JWT``)
   * - ``token/refresh/``
     - refresh (only if ``USE_JWT``)
   * - ``registration/``
     - username, email, password1, password2
   * - ``registration/verify-email/``
     - key
   * - ``registration/resend-email/``
     - email

Settings
--------

Settings go in a ``REST_AUTH`` dictionary. These are the available ones along
with their defaults:

.. literalinclude:: ../../dj_apis_allauth/app_settings.py
   :language: python
   :start-at: DEFAULTS = {
   :end-before: # List of settings that may be
