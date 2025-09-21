# myproject/settings/production.py

from .base import *

# NEVER have DEBUG = True in production
DEBUG = False

# Set your actual domain names
ALLOWED_HOSTS = ['www.your-domain.com', 'api.your-domain.com']

# Security settings
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_SSL_REDIRECT = True
# etc...

# Configure your production database (e.g., PostgreSQL)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'prod_db_name',
        'USER': 'prod_db_user',
        'PASSWORD': 'prod_db_password', # Use environment variables for this!
        'HOST': 'localhost',
        'PORT': '5432',
    }
}