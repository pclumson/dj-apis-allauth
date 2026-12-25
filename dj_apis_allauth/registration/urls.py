from django.urls import path, re_path
from django.views.generic import TemplateView

from .views import RegisterView, ResendEmailVerificationView, VerifyEmailView

urlpatterns = [
    path('', RegisterView.as_view(), name='rest_register'),
    path('verify-email/', VerifyEmailView.as_view(), name='rest_verify_email'),
    path('resend-email/', ResendEmailVerificationView.as_view(), name='rest_resend_email'),

    # These two are only here so that allauth can reverse() them, for example to
    # render the link in the verification e-mail. Override `account_confirm_email`
    # with a page of your own which POSTs the key to `verify-email/`, or use
    # `allauth.account.views.ConfirmEmailView`.
    path(
        'account-confirm-email/<str:key>/', TemplateView.as_view(),
        name='account_confirm_email',
    ),
    re_path(
        r'account-email-verification-sent/?$', TemplateView.as_view(),
        name='account_email_verification_sent',
    ),
]
