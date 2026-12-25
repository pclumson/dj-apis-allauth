"""
Endpoints and settings which used to be broken without any test noticing.
"""
import re

import responses
from allauth.account.models import EmailAddress
from allauth.socialaccount.models import SocialApp
from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
from allauth.socialaccount.providers.oauth2.client import OAuth2Client
from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient, APIRequestFactory

from dj_apis_allauth.registration.views import SocialLoginView

User = get_user_model()
PASSWORD = 'correct-horse-battery'
VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
]


class SimpleEndpointTests(TestCase):
    """The single password `register/` and `login/` endpoints"""

    def setUp(self):
        self.client = APIClient()
        self.data = {'username': 'alice', 'email': 'alice@example.com', 'password': PASSWORD}

    def login(self, name='user_login'):
        return self.client.post(reverse(name), {'username': 'alice', 'password': PASSWORD})

    def test_register_then_login(self):
        response = self.client.post(reverse('user_create'), self.data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data, {'username': 'alice', 'email': 'alice@example.com'})

        user = User.objects.get()
        response = self.login()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.data,
            {'token': user.auth_token.key, 'user_id': user.pk, 'email': 'alice@example.com'},
        )

    def test_register_without_email(self):
        del self.data['email']
        self.assertEqual(self.client.post(reverse('user_create'), self.data).status_code, 201)

    @override_settings(AUTH_PASSWORD_VALIDATORS=VALIDATORS)
    def test_register_honors_password_validators(self):
        for password in ('short', 'alice@example.com'):
            response = self.client.post(reverse('user_create'), {**self.data, 'password': password})
            self.assertEqual(response.status_code, 400)
            self.assertIn('password', response.data)
        self.assertFalse(User.objects.exists())

    def test_login_creates_missing_token(self):
        user = User.objects.create_user('alice', password=PASSWORD)
        response = self.login()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['token'], Token.objects.get(user=user).key)

    def test_login_with_wrong_credentials(self):
        response = self.login()
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.data, {'error': 'Wrong Credentials'})

    @override_settings(ACCOUNT_EMAIL_VERIFICATION='mandatory')
    def test_mandatory_email_verification(self):
        self.client.post(reverse('user_create'), self.data)
        self.assertEqual(len(mail.outbox), 1)
        for name in ('user_login', 'jwt_login'):
            response = self.login(name)
            self.assertEqual(response.status_code, 400)
            self.assertIn('E-mail is not verified.', str(response.data))

        key = re.search(r'confirm-email/([^/\s]+)/', mail.outbox[0].body)[1]
        response = self.client.post(reverse('rest_verify_email'), {'key': key})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(EmailAddress.objects.get().verified)
        for name in ('user_login', 'jwt_login'):
            self.assertEqual(self.login(name).status_code, 200)


class UserDetailsTests(TestCase):
    def test_put_with_unchanged_username(self):
        user = User.objects.create_user('alice', password=PASSWORD)
        User.objects.create_user('bob')
        client = APIClient()
        client.force_authenticate(user)

        response = client.put(reverse('rest_user_details'), {'username': 'alice', 'first_name': 'Al'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['first_name'], 'Al')

        response = client.put(reverse('rest_user_details'), {'username': 'bob'})
        self.assertEqual(response.status_code, 400)


class GoogleLogin(SocialLoginView):
    adapter_class = GoogleOAuth2Adapter
    client_class = OAuth2Client
    callback_url = 'http://localhost/callback'


@override_settings(SOCIALACCOUNT_PROVIDERS={'google': {}})
class GoogleLoginTests(TestCase):
    def setUp(self):
        SocialApp.objects.create(provider='google', name='g', client_id='id', secret='s').sites.add(1)

    def login(self, **data):
        from django.contrib.sessions.backends.db import SessionStore
        request = APIRequestFactory().post('/', data)
        request.session = SessionStore()
        return GoogleLogin.as_view()(request)

    @responses.activate
    def test_rejected_code(self):
        responses.post('https://oauth2.googleapis.com/token', status=400, json={'error': 'invalid_grant'})
        response = self.login(code='abc')
        self.assertEqual(response.status_code, 400)
        self.assertIn('Failed to exchange code', str(response.data))

    @responses.activate
    def test_rejected_access_token(self):
        responses.get('https://www.googleapis.com/oauth2/v2/userinfo', status=401, json={})
        response = self.login(access_token='abc')
        self.assertEqual(response.status_code, 400)
        self.assertIn('Incorrect value', str(response.data))
