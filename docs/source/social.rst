Social login
============

Your app signs the user in with the provider, then sends the resulting access
token or authorization code to your API, which logs the user in.

1. Add the provider
-------------------

Taking Google as an example:

.. code-block:: python
   :caption: settings.py

   INSTALLED_APPS = [
       # ...
       'allauth.socialaccount.providers.google',
   ]

Then add your client id and secret as a *Social application* in the Django
admin. The `allauth documentation
<https://docs.allauth.org/en/latest/socialaccount/providers/index.html>`_ lists
all providers and how to register with them.

2. Add a view
-------------

.. code-block:: python
   :caption: views.py

   from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
   from allauth.socialaccount.providers.oauth2.client import OAuth2Client
   from dj_apis_allauth.registration.views import SocialLoginView


   class GoogleLogin(SocialLoginView):
       adapter_class = GoogleOAuth2Adapter
       # These two are only needed to log in with a code
       client_class = OAuth2Client
       callback_url = 'https://app.example.com/google/callback'

.. code-block:: python
   :caption: urls.py

   urlpatterns = [
       path('accounts/', include('allauth.urls')),
       # ... the URLs from the installation guide
       path('auth/google/', GoogleLogin.as_view(), name='google_login'),
   ]

.. important::

   Social login needs allauth's own URLs. Without them, some logins fail with a
   server error, such as when the e-mail address is already in use. Put them
   first, so that they don't replace your URLs of the same name.

3. Log in
---------

POST either one of these to ``auth/google/``:

- ``code``: the authorization code
- ``access_token``, optionally with ``id_token``

The response is the same as that of ``auth/jwt_login/``.

If there already is an account with the same e-mail address, the login is
rejected. Have the user log in and connect the accounts instead.

Connecting accounts
-------------------

These views from ``dj_apis_allauth.registration.views`` are for users who are
already logged in:

``SocialConnectView``
   Connects a social account. Subclass it just like ``SocialLoginView``.

``SocialAccountListView``
   Lists the connected accounts.

``SocialAccountDisconnectView``
   Disconnects one. Its URL needs the ``pk`` of the account.

.. code-block:: python
   :caption: urls.py

   path('auth/google/connect/', GoogleConnect.as_view(), name='google_connect'),
   path('auth/social/', SocialAccountListView.as_view(), name='social_account_list'),
   path(
       'auth/social/<int:pk>/disconnect/',
       SocialAccountDisconnectView.as_view(),
       name='social_account_disconnect',
   ),
