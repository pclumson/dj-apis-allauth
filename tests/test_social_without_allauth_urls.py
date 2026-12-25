import responses
from allauth.socialaccount.models import SocialAccount, SocialApp
from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import NoReverseMatch, include, path, reverse
from rest_framework.test import APIClient

from . import urls_without_allauth

User = get_user_model()


class WithAllauthURLs:
    urlpatterns = [path('accounts/', include('allauth.urls')), *urls_without_allauth.urlpatterns]


class NoConfirmationURL:
    urlpatterns = urls_without_allauth.social_urlpatterns


@override_settings(ROOT_URLCONF='tests.urls_without_allauth')
class SocialWithoutAllauthURLsTests(TestCase):
    def setUp(self):
        SocialApp.objects.create(provider='google', name='g', client_id='id', secret='s').sites.add(1)
        self.client = APIClient()

    @responses.activate
    def post(self, name='google_login', verified=True):
        responses.get(
            'https://www.googleapis.com/oauth2/v2/userinfo',
            json={'id': '1', 'email': 'alice@example.com', 'name': 'Alice', 'verified_email': verified},
        )
        return self.client.post(reverse(name), {'access_token': 'abc'})

    def test_new_user(self):
        self.assertEqual(self.post().status_code, 200)
        self.assertEqual(SocialAccount.objects.get().user, User.objects.get())

    def test_email_already_in_use(self):
        User.objects.create_user('alice', 'alice@example.com')
        response = self.post()
        self.assertEqual(response.status_code, 400)
        self.assertIn('already registered', str(response.data))
        self.assertFalse(SocialAccount.objects.exists())

    @override_settings(SOCIALACCOUNT_AUTO_SIGNUP=False)
    def test_without_auto_signup(self):
        self.assertEqual(self.post().status_code, 200)
        self.assertEqual(User.objects.count(), 1)

    def test_connect(self):
        user = User.objects.create_user('alice', 'alice@example.com')
        self.client.force_authenticate(user)
        self.assertEqual(self.post('google_connect').status_code, 200)
        self.assertEqual(SocialAccount.objects.get().user, user)

    def test_disabled_user(self):
        user = User.objects.create_user('alice', 'alice@example.com', is_active=False)
        SocialAccount.objects.create(user=user, provider='google', uid='1')
        for urlconf in (urls_without_allauth, WithAllauthURLs):
            with self.subTest(urlconf.__name__), override_settings(ROOT_URLCONF=urlconf):
                response = self.post()
                self.assertEqual(response.status_code, 400)
                self.assertIn('User account is disabled.', str(response.data))

    @override_settings(ROOT_URLCONF=NoConfirmationURL)
    def test_other_missing_urls_are_reported(self):
        # The confirmation e-mail can't be sent, which must not go unnoticed
        with self.assertRaisesMessage(NoReverseMatch, 'account_confirm_email'):
            self.post(verified=False)
