# dj-apis-allauth
Django Rest Framework  API Endpoints secure Authentications . This package is ideal for Mobile Applications or Single Page Application Integration such  as Flutter, VueJs, React, AngularJs etc....

[![Published on Django Packages](https://img.shields.io/badge/Published%20on-Django%20Packages-0c3c26)](https://djangopackages.org/packages/p/dj-apis-allauth/)

# Why this project ?

The maintainer of "dj-rest-auth" is no longer interested in maintaining the project with Django-allauth issues and nor accepting pull requests.
So I have started this project to help the Good cause of Open Source Software greatness lives on.
So anybody that uses this package and willing to help maintain it is more than welcom to fork it and make a pull request.
Thanks.

# What 3.0.0 improves

The same requests, sent to 2.0.0 and to 3.0.0. See the [changelog](https://github.com/pclumson/dj-apis-allauth/blob/main/CHANGELOG.md) for the full list.

![Responses of 2.0.0 and 3.0.0 to the same five requests](https://raw.githubusercontent.com/pclumson/dj-apis-allauth/main/docs/images/before-after-3.0.0.png)

Registration through allauth, which could not be imported in 2.0.0:

![The registration endpoint in the browsable API](https://raw.githubusercontent.com/pclumson/dj-apis-allauth/main/docs/images/registration-3.0.0.png)

# The regular django api token with user's info


<img width="1328" height="981" alt="Screenshot from 2025-09-26 18-56-57" src="https://github.com/user-attachments/assets/0009a3a8-b28b-4585-bc57-e12568e6ded4" />

This is the token and user info

<img width="1328" height="981" alt="Screenshot from 2025-09-26 18-57-16" src="https://github.com/user-attachments/assets/dd410bea-1c83-4e68-a2db-7f92115f296f" />


# This is the JWT token return endpoint

<img width="1328" height="981" alt="Screenshot from 2025-09-26 18-57-57" src="https://github.com/user-attachments/assets/4c097266-404c-4659-bed3-23f5ff84c0fc" />

<img width="1328" height="981" alt="Screenshot from 2025-09-26 18-58-19" src="https://github.com/user-attachments/assets/b3bc8051-6969-4678-a8d7-a69a82a53bdd" />



#  A simple registration page

<img width="1328" height="981" alt="Screenshot from 2025-09-26 18-53-51" src="https://github.com/user-attachments/assets/9405278c-b98e-47a5-b261-26d86e5805e5" />


## Requirements
- Python >= 3.12
- Django >= 5.2
- django-allauth >= 65.11.2

## Quick Setup

Install package

    pip install dj-apis-allauth

Add the apps to `INSTALLED_APPS`, and allauth's middleware, in your django settings.py:

```python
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
```

Add URL patterns

```python
from django.urls import include, path
from django.views.generic import TemplateView

urlpatterns = [
    path('auth/', include('dj_apis_allauth.urls')),
    # Optional: registration through allauth, with e-mail verification
    path('auth/registration/', include('dj_apis_allauth.registration.urls')),
    # Required by `password/reset/`: the page that the e-mailed link points to.
    # It should POST uid, token and the new password to `password/reset/confirm/`
    path(
        'password-reset/<uidb64>/<token>/',
        TemplateView.as_view(template_name='password_reset_confirm.html'),
        name='password_reset_confirm',
    ),
]
```

Then run `python manage.py migrate`.

### Endpoints

Relative to where you included `dj_apis_allauth.urls`:

| Endpoint | Accepts |
| --- | --- |
| `login/` | username, password. Returns the token, user id and e-mail |
| `jwt_login/` | username and/or email, password. Returns a JWT pair if `USE_JWT`, else the token |
| `logout/` | |
| `register/` | username, email, password |
| `user/` | GET, PUT, PATCH |
| `password/change/` | new_password1, new_password2 |
| `password/reset/` | email |
| `password/reset/confirm/` | uid, token, new_password1, new_password2 |
| `token/verify/`, `token/refresh/` | Only if `USE_JWT` |

And to `dj_apis_allauth.registration.urls`:

| Endpoint | Accepts |
| --- | --- |
| `/` | username, email, password1, password2 |
| `verify-email/` | key |
| `resend-email/` | email |

(Optional) Use Http-Only cookies

```python
REST_AUTH = {
    'USE_JWT': True,
    'JWT_AUTH_COOKIE': 'jwt-auth',
    'JWT_AUTH_REFRESH_COOKIE': 'jwt-refresh',
}
```

### Development

    python -m venv .venv && source .venv/bin/activate
    pip install -e . --group dev    # needs pip 25.1 or later

    python manage.py test
    coverage run manage.py test && coverage report
    ruff check .

or, with Poetry 2.2 or later, `poetry install` and `poetry run python manage.py test`.
CI runs the tests against every supported combination of Python and Django.

### Documentation

Work in progress...
https://dj-apis-allauth.readthedocs.io/en/latest/


### Acknowledgements

This project began as a fork of `django-rest-auth` and "dj-rest-auth" . Big thanks to everyone who contributed to that repo!

#### A note from Me
I will be trying my best to maintain this project but anyone is welcom to help maintain it.
There is so many features that I am planning on adding to this.
So feel free to make propositions on features that should be added.
Thanks.
