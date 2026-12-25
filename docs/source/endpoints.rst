Endpoints
=========

The paths below assume the ``auth/`` prefix from :doc:`installation`.

Overview
--------

.. list-table::
   :header-rows: 1
   :widths: 40 15 45

   * - Endpoint
     - Method
     - Accepts
   * - ``auth/register/``
     - POST
     - username, email, password
   * - ``auth/login/``
     - POST
     - username, password
   * - ``auth/jwt_login/``
     - POST
     - username or email, password
   * - ``auth/logout/``
     - POST
     -
   * - ``auth/user/``
     - GET, PUT, PATCH
     - username, first_name, last_name
   * - ``auth/password/change/``
     - POST
     - new_password1, new_password2
   * - ``auth/password/reset/``
     - POST
     - email
   * - ``auth/password/reset/confirm/``
     - POST
     - uid, token, new_password1, new_password2
   * - ``auth/token/verify/`` [#jwt]_
     - POST
     - token
   * - ``auth/token/refresh/`` [#jwt]_
     - POST
     - refresh
   * - ``auth/registration/``
     - POST
     - username, email, password1, password2
   * - ``auth/registration/verify-email/``
     - POST
     - key
   * - ``auth/registration/resend-email/``
     - POST
     - email

.. [#jwt] Only available with ``USE_JWT``. See :doc:`jwt`.

Invalid input gets a ``400`` response, with the errors listed by field.

Logging in
----------

There are two login endpoints:

``auth/login/``
   Takes a username, and returns the token along with basic user info.

``auth/jwt_login/``
   Returns JSON Web Tokens if ``USE_JWT`` is on, and otherwise only the token as
   ``key``. It also starts a Django session, unless ``SESSION_LOGIN`` is off.
   Whether it takes a username, an e-mail address or either one depends on
   allauth's ``ACCOUNT_LOGIN_METHODS``.

.. code-block:: json
   :caption: POST auth/login/

   {"username": "alice", "password": "longpassw0rd!"}

.. code-block:: json
   :caption: 200 OK

   {
     "token": "0864862c7d1e8147f8f0d528856d03fe251235ca",
     "user_id": 1,
     "email": "alice@example.com"
   }

Send the token as ``Authorization: Token <token>`` with later requests.
Logging out deletes it.

Registering
-----------

There are also two ways to register:

``auth/register/``
   Takes a single password, and returns the username and e-mail address. The
   user then logs in.

``auth/registration/``
   Goes through allauth: takes the password twice, sends a confirmation e-mail,
   and returns the token right away unless e-mail verification is mandatory.

Both apply Django's ``AUTH_PASSWORD_VALIDATORS``.

Verifying e-mail addresses
--------------------------

To require a verified address before users can log in, add this to your settings:

.. code-block:: python

   ACCOUNT_EMAIL_VERIFICATION = 'mandatory'

The e-mail links to the URL named ``account_confirm_email``. Override it with a
page of yours which POSTs the ``key`` from its URL to
``auth/registration/verify-email/``:

.. code-block:: python
   :caption: urls.py, after the other URLs

   path(
       'verify-email/<str:key>/',
       TemplateView.as_view(template_name='verify_email.html'),
       name='account_confirm_email',
   ),

.. warning::

   Existing users without a verified address can't log in once this is set.

User details
------------

.. code-block:: json
   :caption: GET auth/user/

   {
     "pk": 1,
     "username": "alice",
     "email": "alice@example.com",
     "first_name": "",
     "last_name": ""
   }

Use PATCH to update some of the fields. The e-mail address is read-only.

Passwords
---------

``auth/password/change/`` is for users who are logged in. Set
``OLD_PASSWORD_FIELD_ENABLED`` to also ask for ``old_password``.

``auth/password/reset/`` e-mails a link to users who forgot theirs. The response
is the same whether or not the address is known.
