import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-kalit-internetga-chiqarishda-ozgartiring')
DEBUG = os.environ.get('DEBUG', '1') == '1'
ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', '*').split(',')
CSRF_TRUSTED_ORIGINS = [o for o in os.environ.get('CSRF_ORIGINS', '').split(',') if o]
INSTALLED_APPS = ['django.contrib.admin', 'django.contrib.auth', 'django.contrib.contenttypes',
                  'django.contrib.sessions', 'django.contrib.messages', 'django.contrib.staticfiles', 'core']
MIDDLEWARE = ['django.middleware.security.SecurityMiddleware', 'whitenoise.middleware.WhiteNoiseMiddleware',
              'django.contrib.sessions.middleware.SessionMiddleware', 'django.middleware.common.CommonMiddleware',
              'django.middleware.csrf.CsrfViewMiddleware', 'django.contrib.auth.middleware.AuthenticationMiddleware',
              'django.contrib.messages.middleware.MessageMiddleware']
ROOT_URLCONF = 'ecolife.urls'
TEMPLATES = [{'BACKEND': 'django.template.backends.django.DjangoTemplates', 'DIRS': [], 'APP_DIRS': True,
              'OPTIONS': {'context_processors': ['django.template.context_processors.request',
                          'django.contrib.auth.context_processors.auth', 'django.contrib.messages.context_processors.messages', 'core.context.modules']}}]
WSGI_APPLICATION = 'ecolife.wsgi.application'
DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': os.environ.get('DB_PATH', BASE_DIR / 'db.sqlite3')}}
LANGUAGE_CODE = 'uz'
TIME_ZONE = 'Asia/Tashkent'
USE_TZ = True
STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STORAGES = {'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'},
            'staticfiles': {'BACKEND': 'whitenoise.storage.CompressedStaticFilesStorage'}}
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOGIN_URL = '/kirish/'
WHITENOISE_USE_FINDERS = True
def _read_env():
    d = {}; f = BASE_DIR / '.env'
    if f.is_file():
        for line in f.read_text(encoding='utf-8-sig').splitlines():
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                k, v = line.split('=', 1); d[k.strip()] = v.strip().strip('"\'')
    return d
_env = _read_env()
_tp = BASE_DIR / 'bot_token.txt'
BOT_TOKEN = os.environ.get('BOT_TOKEN') or (_env.get('BOT_TOKEN') or _env.get('TELEGRAM_BOT_TOKEN') or _env.get('TELEGRAM_TOKEN')) or (_tp.read_text(encoding='utf-8-sig').strip() if _tp.is_file() else '')
BOT_TOKEN = BOT_TOKEN.strip()
if ':' not in BOT_TOKEN: BOT_TOKEN = ''
BOT_USERNAME = (os.environ.get('BOT_USERNAME') or _env.get('BOT_USERNAME', '')).lstrip('@')
