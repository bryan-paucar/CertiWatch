"""
Configuración principal de Django para CertiWatch.

Este archivo contiene:
- Configuración general del proyecto.
- Aplicaciones instaladas.
- Seguridad y middleware.
- Plantillas HTML.
- Conexión con PostgreSQL.
- Configuración de idioma y zona horaria.
- Archivos estáticos.
- Envío de correos electrónicos.
"""

from pathlib import Path
import os
from dotenv import load_dotenv


# ============================================================
# 1. RUTAS Y VARIABLES DE ENTORNO
# ============================================================

# Directorio raíz del proyecto (donde se encuentra manage.py).
BASE_DIR = Path(__file__).resolve().parent.parent

# Cargar las variables privadas almacenadas en el archivo .env.
load_dotenv(BASE_DIR / '.env')


# ============================================================
# 2. SEGURIDAD Y CONFIGURACIÓN GENERAL
# ============================================================

# Clave secreta de Django. Se obtiene del archivo .env.
SECRET_KEY = os.environ['SECRET_KEY']

# Modo de depuración: True durante el desarrollo.
# En producción deberá establecerse en False.
DEBUG = True

# Dominios o direcciones permitidos para acceder a la aplicación.
ALLOWED_HOSTS = []


# ============================================================
# 3. APLICACIONES INSTALADAS
# ============================================================

INSTALLED_APPS = [

    # Aplicaciones internas de Django.
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Aplicaciones propias de CertiWatch.
    'accounts',
    'domains',
    'certificates',
    'notifications',
]


# ============================================================
# 4. MIDDLEWARE
# ============================================================

# Componentes que procesan las solicitudes y respuestas HTTP.
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


# ============================================================
# 5. CONFIGURACIÓN DE URLS Y SERVIDORES
# ============================================================

# Archivo principal de rutas del proyecto.
ROOT_URLCONF = 'config.urls'

# Configuración de la aplicación WSGI.
WSGI_APPLICATION = 'config.wsgi.application'


# ============================================================
# 6. PLANTILLAS HTML
# ============================================================

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',

        # Directorio común de plantillas HTML del proyecto.
        'DIRS': [BASE_DIR / 'templates'],

        # Permite buscar plantillas dentro de las aplicaciones.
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


# ============================================================
# 7. BASE DE DATOS: POSTGRESQL
# ============================================================

# Las credenciales se obtienen del archivo .env.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME'),
        'USER': os.getenv('DB_USER'),
        'PASSWORD': os.getenv('DB_PASSWORD'),
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '5432'),
    }
}


# ============================================================
# 8. MODELO DE USUARIO
# ============================================================

# Utilizar el modelo User personalizado de la aplicación accounts.
AUTH_USER_MODEL = 'accounts.User'


# ============================================================
# 9. VALIDACIÓN DE CONTRASEÑAS
# ============================================================

# Validadores de seguridad proporcionados por Django.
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


# ============================================================
# 10. IDIOMA Y ZONA HORARIA
# ============================================================

# Idioma predeterminado de la aplicación.
LANGUAGE_CODE = 'es-es'

# Zona horaria utilizada por el proyecto.
TIME_ZONE = 'Europe/Madrid'

# Activar el sistema de traducciones de Django.
USE_I18N = True

# Utilizar fechas y horas con información de zona horaria.
USE_TZ = True


# ============================================================
# 11. ARCHIVOS ESTÁTICOS
# ============================================================

# URL utilizada para acceder a CSS, JavaScript e imágenes.
STATIC_URL = 'static/'


# ============================================================
# 12. ENVÍO DE CORREOS ELECTRÓNICOS
# ============================================================

# Durante el desarrollo, los correos se muestran en la terminal.
# En producción se configurará un servidor SMTP.
MAILERS = {
    'default': {
        'BACKEND': 'django.core.mail.backends.console.EmailBackend',
    },
}


# ============================================================
# 13. CONFIGURACIÓN DE CLAVES PRIMARIAS
# ============================================================

# Tipo de identificador utilizado por defecto en los modelos.
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# ============================================================
# 14. COMPROBACIONES DE CERTIFICADOS
# ============================================================

# Intervalo mínimo, en segundos, entre comprobaciones TLS de un mismo dominio.
# Se aplica a las comprobaciones manuales y a las automáticas.
CERTIFICATE_CHECK_MIN_INTERVAL_SECONDS = 60
