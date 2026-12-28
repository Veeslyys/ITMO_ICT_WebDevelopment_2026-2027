import os, secrets
from pathlib import Path
BASE = Path(__file__).resolve().parent.parent
SECRET_KEY = os.getenv('SECRET_KEY') or secrets.token_hex(32)
DEBUG = True
ALLOWED_HOSTS = ['localhost','127.0.0.1']
ROOT_URLCONF = 'django_project_veselkov.urls'
INSTALLED_APPS = ['django.contrib.'+x for x in 'admin auth contenttypes sessions messages staticfiles'.split()] + ['project_first_app']
AUTH_USER_MODEL = 'project_first_app.Owner'
MIDDLEWARE = ['django.'+x for x in [
    'contrib.sessions.middleware.SessionMiddleware','middleware.common.CommonMiddleware',
    'middleware.csrf.CsrfViewMiddleware','contrib.auth.middleware.AuthenticationMiddleware',
    'contrib.messages.middleware.MessageMiddleware']]
TEMPLATES = [
    dict(BACKEND='django.template.backends.jinja2.Jinja2', DIRS=[BASE/'templates']),
    dict(BACKEND='django.template.backends.django.DjangoTemplates', APP_DIRS=True,
         OPTIONS={'context_processors':['django.template.context_processors.request',
         'django.contrib.auth.context_processors.auth','django.contrib.messages.context_processors.messages']})]
DATABASES = {'default':dict(ENGINE='django.db.backends.postgresql', NAME=os.getenv('PGDATABASE','flights'),
    USER=os.getenv('PGUSER',''), PASSWORD=os.getenv('PGPASSWORD',''), HOST=os.getenv('PGHOST',''))}
LANGUAGE_CODE = 'ru'
TIME_ZONE = 'Europe/Moscow'
USE_TZ = False
STATIC_URL = '/static/'
DEFAULT_AUTO_FIELD = 'django.db.models.AutoField'
LOGIN_URL = '/login/'
LOGIN_REDIRECT_URL = '/'
