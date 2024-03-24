
from pathlib import Path
import os


# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.0/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'secret-key'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = ['*']


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'authentication',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'joinup.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'joinup.wsgi.application'
ASGI_APPLICATION = 'joinup.asgi.application'


# Database
# https://docs.djangoproject.com/en/5.0/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Password validation
# https://docs.djangoproject.com/en/5.0/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.0/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.0/howto/static-files/

STATIC_URL = 'static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'static')


# Default primary key field type
# https://docs.djangoproject.com/en/5.0/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Authentication
# For the sake of convenience, we're using a mocked token registry to protect API
# See production config (joinup/settings/pro) to a real world config example using a external auth provider
CREATE_CLIENT_ROLE = 'create-client'
READ_CLIENT_ROLE = 'read-client'
AUTH_TOKENS = {
    'joinup-code-test-token-1': {
        'email': 'admin_user@example.com',
        'active': True,
        'permissions': [
            CREATE_CLIENT_ROLE,
            READ_CLIENT_ROLE,
        ],
    },
    'joinup-code-test-token-2': {
        'email': 'client_user_can_read@example.com',
        'active': True,
        'permissions': [
            READ_CLIENT_ROLE
        ],
    },
    'joinup-code-test-token-3': {
        'email': 'active_client_user_cannot_read@example.com',
        'active': True,
        'permissions': [],
    },
    'joinup-code-test-token-4': {
        'email': 'inactive_client_user_can_read@example.com',
        'active': False,
        'permissions': [
            READ_CLIENT_ROLE,
        ],
    }
}

# Email messages config
EMAIL_BACKEND = 'django.core.mail.backends.dummy.EmailBackend'
EMAIL_FROM_ADDR = 'joinup-code-test@example.com'
EMAIL_SUBJECT = 'About your joinup account'
EMAIL_MESSAGE = 'You\'re successfully registered'

# SMS messages config
SMS_MESSAGE = 'You\'re successfully registered'
SMS_ORIGINATOR = '+34666666666'
SMS_BACKEND = 'sms.backends.dummy.SmsBackend'
