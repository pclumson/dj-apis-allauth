JSON Web Tokens
===============

.. code-block:: python
   :caption: settings.py

   REST_AUTH = {
       'USE_JWT': True,
       'JWT_AUTH_COOKIE': 'jwt-auth',
       'JWT_AUTH_REFRESH_COOKIE': 'jwt-refresh',
       'JWT_AUTH_SECURE': True,  # only send the cookies over HTTPS
       'SESSION_LOGIN': False,
   }

   REST_FRAMEWORK = {
       'DEFAULT_AUTHENTICATION_CLASSES': [
           'dj_apis_allauth.jwt_auth.JWTCookieAuthentication',
       ],
   }

During local development without HTTPS, leave ``JWT_AUTH_SECURE`` off.

Logging in
----------

Use ``auth/jwt_login/``. It returns the access token, and sets both cookies:

.. code-block:: json
   :caption: 200 OK

   {
     "access": "eyJhbGciOi...",
     "refresh": "",
     "user": {
       "pk": 1,
       "username": "alice",
       "email": "alice@example.com",
       "first_name": "",
       "last_name": ""
     }
   }

``refresh`` is empty on purpose: the cookies are HTTP-only, so that scripts
can't read the refresh token.

Browser or mobile app?
----------------------

.. tab-set::

   .. tab-item:: Browser

      Cookies are sent automatically, so there is no token to store. Set
      ``JWT_AUTH_COOKIE_USE_CSRF`` to ``True`` to have requests authenticated by
      cookie checked for a CSRF token.

   .. tab-item:: Mobile app

      Set ``JWT_AUTH_HTTPONLY`` to ``False`` to get the refresh token in the
      response. Then send the access token as a header:

      .. code-block:: text

         Authorization: Bearer <access>

Refreshing
----------

POST to ``auth/token/refresh/`` for a new access token. The refresh token is
read from the cookie, or from ``refresh`` in the request.

Token lifetimes and rotation are up to `Simple JWT
<https://django-rest-framework-simplejwt.readthedocs.io/en/latest/settings.html>`_
and its ``SIMPLE_JWT`` setting.

Logging out
-----------

``auth/logout/`` removes the cookies. To invalidate the refresh token on the
server too, install Simple JWT's blacklist and run ``migrate``:

.. code-block:: python

   INSTALLED_APPS = [
       # ...
       'rest_framework_simplejwt.token_blacklist',
   ]

.. note::

   An access token keeps working until it expires, even after logging out, so
   keep its lifetime short.
