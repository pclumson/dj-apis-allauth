Installation
============

1. Install the package
----------------------

.. code-block:: console

   $ pip install dj-apis-allauth

2. Update your settings
-----------------------

Keep what is already there, and add:

.. code-block:: python
   :caption: settings.py

   INSTALLED_APPS = [
       # ...
       'django.contrib.sites',
       'allauth',
       'allauth.account',
       'allauth.socialaccount',
       'rest_framework',
       'rest_framework.authtoken',
       'dj_apis_allauth',
   ]

   MIDDLEWARE = [
       # ...
       'allauth.account.middleware.AccountMiddleware',
   ]

   SITE_ID = 1

   REST_FRAMEWORK = {
       'DEFAULT_AUTHENTICATION_CLASSES': [
           'rest_framework.authentication.TokenAuthentication',
       ],
   }

To use JSON Web Tokens instead, see :doc:`jwt`.

3. Add the URLs
---------------

.. code-block:: python
   :caption: urls.py

   from django.urls import include, path
   from django.views.generic import TemplateView

   urlpatterns = [
       # ...
       path('auth/', include('dj_apis_allauth.urls')),
       path('auth/registration/', include('dj_apis_allauth.registration.urls')),
       path(
           'password-reset/<uidb64>/<token>/',
           TemplateView.as_view(template_name='password_reset_confirm.html'),
           name='password_reset_confirm',
       ),
   ]

.. important::

   ``password_reset_confirm`` is the page that the password reset e-mail links
   to, and you provide it. It should POST the ``uid`` and ``token`` from its URL,
   along with the new password, to ``password/reset/confirm/``. Without a URL of
   that name, requesting a password reset fails.

4. Create the tables
--------------------

.. code-block:: console

   $ python manage.py migrate

5. Try it
---------

Start the server with ``python manage.py runserver``, then register and log in:

.. code-block:: console

   $ curl http://localhost:8000/auth/register/ -d username=alice -d email=alice@example.com -d password=longpassw0rd!
   $ curl http://localhost:8000/auth/login/ -d username=alice -d password=longpassw0rd!

The second one returns a token, which goes in the ``Authorization`` header from
then on:

.. code-block:: console

   $ curl http://localhost:8000/auth/user/ -H "Authorization: Token <token>"

You can also open the endpoints in a browser, to use REST Framework's forms.
