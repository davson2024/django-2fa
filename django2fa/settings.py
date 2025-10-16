"""
Django settings for django2fa project.
"""

from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-k=!*pn72up$%2^t2@&lb&r%n_j3t5kf#m7)!e5gsudh=^24kiu'

DEBUG = True
ALLOWED_HOSTS = ["*"]

# --------------------------------------------------
# 1️⃣ APPLICATIONS
# --------------------------------------------------
INSTALLED_APPS = [
    # Django apps de base
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Authentification à deux facteurs
    'django_otp',                        # Base du framework OTP
    'django_otp.plugins.otp_totp',       # Codes temporaires (Google Authenticator)
    'django_otp.plugins.otp_static',     # Codes statiques (backup)
    'django_otp.plugins.otp_email',      # Envoi de codes par e-mail (facultatif)

    'two_factor',                        # App principale de 2FA
    'two_factor.plugins.phonenumber',    # Plugin téléphone (facultatif)
    'two_factor.plugins.email',          # Plugin e-mail (facultatif)
    # Tes apps locales
    'accounts',
]

# --------------------------------------------------
# 2️⃣ MIDDLEWARE
# --------------------------------------------------
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django_otp.middleware.OTPMiddleware',  # ✅ AJOUT : gestion des sessions OTP
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'django2fa.urls'

# --------------------------------------------------
# 3️⃣ CONFIGURATION LOGIN/LOGOUT
# --------------------------------------------------
LOGIN_URL = 'two_factor:login'
LOGIN_REDIRECT_URL = 'two_factor:profile'
LOGOUT_REDIRECT_URL = 'two_factor:login'  # ❌ tu avais mis une virgule inutile

# --------------------------------------------------
# 4️⃣ PARAMÈTRES DE TWO FACTOR
# --------------------------------------------------
TWO_FACTOR_PATCH_ADMIN = True
TWO_FACTOR_STRICT = True  # ❌ tu avais écrit TWO_FACTOR_STRIC (manquait un T)

# --------------------------------------------------
# 5️⃣ AUTH USER MODEL
# --------------------------------------------------
AUTH_USER_MODEL = 'accounts.STUser'

# --------------------------------------------------
# 6️⃣ TEMPLATES
# --------------------------------------------------
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # ✅ utile si tu ajoutes des templates personnalisés
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'django2fa.wsgi.application'

# --------------------------------------------------
# 7️⃣ DATABASE
# --------------------------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# --------------------------------------------------
# 8️⃣ PASSWORD VALIDATORS
# --------------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# --------------------------------------------------
# 9️⃣ INTERNATIONALISATION
# --------------------------------------------------
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# --------------------------------------------------
# 🔟 STATIC FILES
# --------------------------------------------------
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
