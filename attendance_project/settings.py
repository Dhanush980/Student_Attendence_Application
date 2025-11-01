"""
Django settings for attendance_project project.
Customized and enhanced for the Attendance Management System.
"""

from pathlib import Path
import os

# ---------------------------------------
# PATH SETTINGS
# ---------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent


# ---------------------------------------
# SECURITY SETTINGS
# ---------------------------------------
SECRET_KEY = 'django-insecure-9qybeo7k#wnp4&nj^1&l77fujja4el7j7^3)y+85nv+ox)tgl='
DEBUG = True

# When deploying, set your domain/IP here
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']


# ---------------------------------------
# APPLICATIONS
# ---------------------------------------
INSTALLED_APPS = [
    # Default Django apps
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Local app
    'attendance.apps.AttendanceConfig',

    # Optional: you can add more later
    # 'django_extensions',
    # 'rest_framework',  # For APIs if needed
]


# ---------------------------------------
# MIDDLEWARE
# ---------------------------------------
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


# ---------------------------------------
# URL & WSGI SETTINGS
# ---------------------------------------
ROOT_URLCONF = 'attendance_project.urls'
WSGI_APPLICATION = 'attendance_project.wsgi.application'
ASGI_APPLICATION = 'attendance_project.asgi.application'


# ---------------------------------------
# TEMPLATES
# ---------------------------------------
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Allows using a global templates folder
        'DIRS': [BASE_DIR / 'templates'],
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


# ---------------------------------------
# DATABASE
# ---------------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # Simple for dev; can switch to PostgreSQL/MySQL later
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# ---------------------------------------
# PASSWORD VALIDATION
# ---------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# ---------------------------------------
# INTERNATIONALIZATION
# ---------------------------------------
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'  # 🕒 Changed for Indian timezone
USE_I18N = True
USE_TZ = True


# ---------------------------------------
# STATIC & MEDIA FILES
# ---------------------------------------
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / "static"]

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / "media"


# ---------------------------------------
# DEFAULT AUTO FIELD
# ---------------------------------------
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# ---------------------------------------
# MESSAGES CONFIG (for success/error notifications)
# ---------------------------------------
from django.contrib.messages import constants as messages
MESSAGE_TAGS = {
    messages.DEBUG: 'debug',
    messages.INFO: 'info',
    messages.SUCCESS: 'success',
    messages.WARNING: 'warning',
    messages.ERROR: 'danger',
}
