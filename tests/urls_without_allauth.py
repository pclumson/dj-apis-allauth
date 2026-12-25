"""An API-only project: none of allauth's own pages are available"""
from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
from django.urls import include, path

from dj_apis_allauth.registration.views import SocialConnectView, SocialLoginView


class GoogleLogin(SocialLoginView):
    adapter_class = GoogleOAuth2Adapter


class GoogleConnect(SocialConnectView):
    adapter_class = GoogleOAuth2Adapter


social_urlpatterns = [
    path('google/', GoogleLogin.as_view(), name='google_login'),
    path('google/connect/', GoogleConnect.as_view(), name='google_connect'),
]

urlpatterns = [
    path('registration/', include('dj_apis_allauth.registration.urls')),
    *social_urlpatterns,
]
