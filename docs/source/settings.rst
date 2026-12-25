Settings
========

All settings go in one dictionary, and all are optional:

.. code-block:: python
   :caption: settings.py

   REST_AUTH = {
       'OLD_PASSWORD_FIELD_ENABLED': True,
   }

Behaviour
---------

.. list-table::
   :header-rows: 1
   :widths: 45 15 40

   * - Setting
     - Default
     - Description
   * - ``SESSION_LOGIN``
     - ``True``
     - Also start a Django session when logging in with ``jwt_login/``
   * - ``OLD_PASSWORD_FIELD_ENABLED``
     - ``False``
     - Ask for ``old_password`` when changing a password
   * - ``LOGOUT_ON_PASSWORD_CHANGE``
     - ``False``
     - End the current session when the password is changed
   * - ``PASSWORD_RESET_USE_SITES_DOMAIN``
     - ``False``
     - Use the domain of the current ``Site`` in reset links, not that of the request

Tokens
------

``TOKEN_MODEL``
   The token model, by default ``rest_framework.authtoken.models.Token``. Set it
   to ``None`` if you only use JWT or sessions; ``login/`` needs it, however.

``TOKEN_CREATOR``
   Function that returns the token of a user, called with the token model, the
   user and the serializer. The serializer is ``None`` for ``login/``.

JWT
---

See :doc:`jwt` for how to use these.

.. list-table::
   :header-rows: 1
   :widths: 45 15 40

   * - Setting
     - Default
     - Description
   * - ``USE_JWT``
     - ``False``
     - Use JSON Web Tokens
   * - ``JWT_AUTH_COOKIE``
     - ``None``
     - Name of the access token cookie. No cookie if ``None``
   * - ``JWT_AUTH_REFRESH_COOKIE``
     - ``None``
     - Name of the refresh token cookie. No cookie if ``None``
   * - ``JWT_AUTH_REFRESH_COOKIE_PATH``
     - ``'/'``
     - Path of the refresh token cookie
   * - ``JWT_AUTH_SECURE``
     - ``False``
     - Only send the cookies over HTTPS
   * - ``JWT_AUTH_HTTPONLY``
     - ``True``
     - Hide the cookies from scripts, and leave the refresh token out of responses
   * - ``JWT_AUTH_SAMESITE``
     - ``'Lax'``
     - ``SameSite`` attribute of the cookies
   * - ``JWT_AUTH_COOKIE_DOMAIN``
     - ``None``
     - Domain of the cookies
   * - ``JWT_AUTH_RETURN_EXPIRATION``
     - ``False``
     - Include the expiration times when logging in
   * - ``JWT_AUTH_COOKIE_USE_CSRF``
     - ``False``
     - Check for a CSRF token if authenticated by cookie
   * - ``JWT_AUTH_COOKIE_ENFORCE_CSRF_ON_UNAUTHENTICATED``
     - ``False``
     - Check for a CSRF token if there is no cookie, too. This includes logging in

Serializers
-----------

To customize an endpoint, subclass its serializer and set the dotted path to
your class. For example, to store a name at ``registration/``:

.. code-block:: python
   :caption: accounts/serializers.py

   from dj_apis_allauth.registration.serializers import RegisterSerializer
   from rest_framework import serializers


   class MyRegisterSerializer(RegisterSerializer):
       first_name = serializers.CharField(max_length=150)

       def custom_signup(self, request, user):
           user.first_name = self.validated_data['first_name']
           user.save(update_fields=['first_name'])

.. code-block:: python
   :caption: settings.py

   REST_AUTH = {
       'REGISTER_SERIALIZER': 'accounts.serializers.MyRegisterSerializer',
   }

The defaults are in ``dj_apis_allauth.serializers`` unless noted otherwise:

.. list-table::
   :header-rows: 1

   * - Setting
     - Default
   * - ``LOGIN_SERIALIZER``
     - ``LoginSerializer``
   * - ``TOKEN_SERIALIZER``
     - ``TokenSerializer``
   * - ``JWT_SERIALIZER``
     - ``JWTSerializer``
   * - ``JWT_SERIALIZER_WITH_EXPIRATION``
     - ``JWTSerializerWithExpiration``
   * - ``JWT_TOKEN_CLAIMS_SERIALIZER``
     - ``rest_framework_simplejwt.serializers.TokenObtainPairSerializer``
   * - ``USER_DETAILS_SERIALIZER``
     - ``UserDetailsSerializer``
   * - ``PASSWORD_RESET_SERIALIZER``
     - ``PasswordResetSerializer``
   * - ``PASSWORD_RESET_CONFIRM_SERIALIZER``
     - ``PasswordResetConfirmSerializer``
   * - ``PASSWORD_CHANGE_SERIALIZER``
     - ``PasswordChangeSerializer``
   * - ``REGISTER_SERIALIZER``
     - ``dj_apis_allauth.registration.serializers.RegisterSerializer``

``LOGIN_SERIALIZER`` is for ``jwt_login/``. The ``login/`` and ``register/``
endpoints don't have a setting; subclass their views instead.

``REGISTER_PERMISSION_CLASSES`` sets who may use ``registration/``. By default
that is everyone: ``('rest_framework.permissions.AllowAny',)``.
