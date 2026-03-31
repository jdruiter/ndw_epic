"""
NDW portfolio Management systeem
"""

from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/
TIME_ZONE = 'Europe/Amsterdam'

# Django slaat alles op in UTC in de database, en converteert automatisch naar lokale tijd
USE_TZ = True

# Format dates, numbers and calendar to current locale
USE_L10N = False    

# Static files (CSS, JavaScript, Images)
STATIC_URL = 'static/'

# Collect static files to here
STATIC_ROOT = BASE_DIR / 'www'  
# STATIC_ROOT = os.path.join(BASE_DIR, 'collected_static')  # collect static files to here

STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# Translations
# Enable English and Dutch translations
# USE_I18N = True 
# LANGUAGE_CODE = 'nl-NL'  # nl-NL, en-us
# user can choose between these languages:
# LANGUAGES = (
#     ('nl', 'Dutch'),
#     ('en', 'English'),
# )

# LOCALE_PATHS = [
#     BASE_DIR / 'locale',
# ]



# -- LOCAL settings

VERSION = 'DEV'
DEBUG = True
BASE_URL = 'http://localhost:8000'  # without slash yes




# -- LIVE settings

# DEBUG = False
# ALLOWED_HOSTS = ['localhost', '127.0.0.1' ]
# BASE_URL = 'https://ndw.nl/portfolioManagement'


# -- 


INSTALLED_APPS = [
    # 'unfold',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # 'widget_tweaks',
    # 'django_extensions',
    # 'django_object_actions',
    # custom apps:  
    'portfolio'  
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

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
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



DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


ROOT_URLCONF = 'portfolioManagement.urls'
WSGI_APPLICATION = 'portfolioManagement.wsgi.application'

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-2-op$3(6xqtdggi(s!%bnn1f-9vwk1#&!sm0batskwcm2=kzcq'


DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'