# Changelog

## 3.0.0

### Behaviour changes
- `ACCOUNT_EMAIL_VERIFICATION = 'mandatory'` is now enforced by `login/` and `jwt_login/`. It was
  silently ignored. Users without a verified allauth `EmailAddress` can't log in under that setting.
- `register/` applies `AUTH_PASSWORD_VALIDATORS`, and sends the verification e-mail if it is mandatory.
- `ACCOUNT_LOGIN_METHODS` with a single method is respected by `jwt_login/`.
- `SocialLoginView` and `SocialConnectView` are based on `JwtLoginView`, not `LoginView`.
- Requires Django 5.2 or later. `drf-spectacular` is no longer installed, as nothing used it.

### Fixed
- `dj_apis_allauth.registration` could not be imported: `RegisterSerializer` was missing.
- `verify-email/` crashed, and `resend-email/` did not accept POST.
- Social login and connect views did not perform the social login.
- Social login with a `code` crashed; errors from the provider are reported as a 400.
- Twitter login used a session key which newer allauth releases don't look at.
- Social login and connect crashed unless allauth's own URLs were included.
- Disabled users got a token from social login. It is now rejected with a 400.
- `login/` crashed for users without a token.
- `PUT user/` with an unchanged username was rejected.
- `__version__` matches the installed version.
