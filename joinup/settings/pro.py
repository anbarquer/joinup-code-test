
from base import *

DEBUG = False

# Change this on production if needed
ALLOWED_HOSTS = ['*']

# Add OIDC system to installed apps
INSTALLED_APPS += [
    'mozilla_django_oidc',
]

# Use custom authentication backend for user creation mapping from external user system if needed
AUTHENTICATION_BACKENDS = (
    'authentication.backends.JoinupOIDCBackend',
)

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': os.environ.get('POSTGRES_DB'),
        'USER': os.environ.get('POSTGRES_USER'),
        'PASSWORD': os.environ.get('POSTGRES_PASSWORD'),
        'HOST': os.environ.get('POSTGRES_URI'),
        'PORT': os.environ.get('POSTGRES_PORT'),
    }
}

# Remove DRF HTML console:
# https://stackoverflow.com/questions/31507211/how-to-restrict-django-rest-framework-browsable-api-interface-to-admin-users
#
# Use an external OIDC provider for auth like Keycloak
# See https://mozilla-django-oidc.readthedocs.io/en/stable/ DRF integration
#
"""
REST_FRAMEWORK = {
    'DEFAULT_RENDERER_CLASSES': (
        'rest_framework.renderers.JSONRenderer',
    ),
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'mozilla_django_oidc.contrib.drf.OIDCAuthentication',
        'rest_framework.authentication.SessionAuthentication',
        # other authentication classes, if needed
    ),
}
"""

# OIDC config example for mozilla-django-oidc
# https://mozilla-django-oidc.readthedocs.io/en/stable/settings.html

"""
# OIDC config
REALM = os.environ.get('REALM')
OIDC_RP_CLIENT_ID = os.environ.get('OIDC_RP_CLIENT_ID')
OIDC_RP_CLIENT_SECRET = os.environ.get('OIDC_RP_CLIENT_SECRET')


OIDC_RP_SIGN_ALGO = os.environ.get('OIDC_RP_SIGN_ALGO')
OIDC_OP_JWKS_ENDPOINT = os.environ.get(
    'OIDC_OP_JWKS_ENDPOINT',
    '{base_url}/auth/realms/{realm}/protocol/openid-connect/certs'
).format(
    base_url=IDP_BASE_URL,
    realm=REALM,
)
OIDC_OP_USER_ENDPOINT = os.environ.get(
    'OIDC_OP_USER_ENDPOINT',
    '{base_url}/auth/realms/{realm}/protocol/openid-connect/userinfo'
).format(
    base_url=IDP_BASE_URL,
    realm=REALM,
)
OIDC_OP_AUTHORIZATION_ENDPOINT = os.environ.get(
    'OIDC_OP_AUTHORIZATION_ENDPOINT',
    '{base_url}/auth/realms/{realm}/protocol/openid-connect/auth'
).format(
    base_url=IDP_BASE_URL,
    realm=REALM,
)
OIDC_OP_TOKEN_ENDPOINT = os.environ.get(
    'OIDC_OP_TOKEN_ENDPOINT',
    '{base_url}/auth/realms/{realm}/protocol/openid-connect/token'
).format(
    base_url=IDP_BASE_URL,
    realm=REALM,
)
"""

# Email messages config
# Use production email server config. See https://docs.djangoproject.com/en/5.0/topics/email/
EMAIL_BACKEND = 'django.core.mail.backends.dummy.EmailBackend'
EMAIL_FROM_ADDR = 'joinup-code-test@example.com'
EMAIL_SUBJECT = 'About your joinup account'
EMAIL_MESSAGE = 'You\'re successfully registered'

# SMS messages config
# Use production sms server config. See https://pypi.org/project/django-sms/#obtaining-an-instance-of-an-sms-backend
SMS_MESSAGE = 'You\'re successfully registered'
SMS_ORIGINATOR = '+34666666666'
SMS_BACKEND = 'sms.backends.dummy.SmsBackend'


# Configure Celery with Django
# https://docs.celeryq.dev/en/main/django/first-steps-with-django.html
CELERY_BROKER_URL = os.environ.get('CELERY_BROKER_URL')
CELERY_RESULT_BACKEND = os.environ.get('CELERY_RESULT_BACKEND')
