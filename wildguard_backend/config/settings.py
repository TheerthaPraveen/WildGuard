"""
Django Settings Configuration
MongoDB (Local) and REST framework configuration for WildGuard backend.
"""

import os
from pathlib import Path

# Build paths
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables (only for non-Mongo settings)
from dotenv import load_dotenv
load_dotenv(BASE_DIR / '.env')

# -------------------------
# Security
# -------------------------
SECRET_KEY = os.environ.get(
    'DJANGO_SECRET_KEY',
    'wildguard-insecure-key-change-in-production'
)

DEBUG = os.environ.get('DEBUG', 'True') == 'True'
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# Mongo configuration values exposed to the app
MONGO_HOST = os.environ.get('MONGO_HOST', 'mongodb://127.0.0.1:27017')
MONGO_DB = os.environ.get('MONGO_DB', 'Wildguard')

# -------------------------
# Installed Apps
# -------------------------
INSTALLED_APPS = [
    'django.contrib.contenttypes',
    'django.contrib.auth',
    'rest_framework',
    'corsheaders',
    'detection',
    'admin_module',
    'user_module',
    'accounts'
]

# -------------------------
# URL Configuration
# -------------------------
ROOT_URLCONF = 'config.urls'

# -------------------------
# Middleware
# -------------------------
MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.middleware.common.CommonMiddleware',
]

# -------------------------
# CORS Configuration
# -------------------------
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:5173",
]

CORS_ALLOW_CREDENTIALS = True

# -------------------------
# MongoDB connection (optional)
# Gracefully handle missing or incompatible mongoengine/pymongo packages
# -------------------------
try:
    import mongoengine as me
    _mongo_import_error = None
except Exception as _e:
    me = None
    _mongo_import_error = _e
    import logging
    logging.getLogger('wildguard').warning("mongoengine import failed: %s", _e)

if me is not None:
    try:
        me.disconnect_all()
        me.connect(
            db=os.environ.get('MONGO_DB', 'Wildguard'),
            host=os.environ.get('MONGO_HOST', 'mongodb://127.0.0.1:27017')
        )
        MONGO_AVAILABLE = True
    except Exception as _e:
        MONGO_AVAILABLE = False
        import logging
        logging.getLogger('wildguard').warning("mongoengine connection failed: %s", _e)
else:
    MONGO_AVAILABLE = False

# -------------------------
# REST Framework
# -------------------------
REST_FRAMEWORK = {
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_FILTER_BACKENDS': [
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],
}

# -------------------------
# JWT Configuration
# -------------------------
JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', 'wildguard-jwt-secret')
JWT_ALGORITHM = 'HS256'
JWT_EXPIRY_HOURS = 24

# -------------------------
# Media files
# -------------------------
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# -------------------------
# Logging
# -------------------------
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
        'file': {
            'class': 'logging.FileHandler',
            'filename': os.path.join(BASE_DIR, 'logs', 'wildguard.log'),
        },
    },
    'loggers': {
        'django': {
            'handlers': ['console', 'file'],
            'level': 'INFO',
        },
        'wildguard': {
            'handlers': ['console', 'file'],
            'level': 'DEBUG',
        },
    },
}

# Create required directories
os.makedirs(os.path.join(BASE_DIR, 'logs'), exist_ok=True)
os.makedirs(MEDIA_ROOT, exist_ok=True)

# -------------------------
# Auto Detection Generator
# -------------------------
AUTO_GENERATE_DETECTIONS = False

