# Configuración de archivos estáticos de CertiWatch

**Fecha:** 23 de diciembre de 2026\
**Área:** Frontend y configuración de Django\
**Estado:** Propuesta técnica documentada; pendiente de integración y
validación.

## 1. Situación detectada

Durante la preparación del frontend se comprobó que los archivos
estáticos del proyecto están organizados en la carpeta `static/` situada
en la raíz del repositorio:

``` text
static/
├── css/
│   └── base.css
├── images/
│   ├── certiwatch-logo-claro.webp
│   └── certiwatch-logo-oscuro.webp
└── js/
```

En `config/settings.py` está definida la variable:

``` python
STATIC_URL = 'static/'
```

Sin embargo, no se encontró una configuración `STATICFILES_DIRS` que
indique a Django que también debe buscar archivos estáticos en la
carpeta `static/` de la raíz del proyecto.

La comprobación realizada con:

``` powershell
python manage.py findstatic css/base.css --verbosity 2
```

devolvió `No matching file found for 'css/base.css'` y mostró que Django
solo estaba buscando en la carpeta de archivos estáticos de Django
Admin.

## 2. Ajuste propuesto

Añadir en la sección de archivos estáticos de `config/settings.py`:

``` python
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]
```

Esta configuración indica a Django que debe buscar archivos estáticos
adicionales en la carpeta `static/` ubicada en la raíz del proyecto.

La definición de `STATIC_URL` se mantiene. El ajuste no requiere
modificar modelos, migraciones, datos de la base de datos ni rutas URL.

## 3. Alcance e impacto

El ajuste permite que Django localice los recursos del frontend, entre
ellos:

-   Hojas de estilo CSS.
-   Archivos JavaScript.
-   Imágenes y logotipos de CertiWatch.

La configuración afecta a `config/settings.py`, un archivo compartido
del proyecto. Por ello, el cambio debe mantenerse coordinado con el
equipo y revisarse antes de integrarlo en la rama común.

## 4. Validación prevista

Después de incorporar el ajuste, comprobar la detección del archivo CSS
mediante:

``` powershell
python manage.py findstatic css/base.css --verbosity 2
```

El resultado esperado es que Django encuentre el archivo en la carpeta
`static/css/` del proyecto.

También se debe ejecutar:

``` powershell
python manage.py check
```

para comprobar que no haya errores en la configuración de Django.

## 5. Coordinación

Bryan respondió:

> Oki, pues crea un archivo .md con esa infor y súbelo a las fuentes del
> proyecto.

Esta respuesta confirma la solicitud de documentar el ajuste en un
archivo Markdown y añadirlo a las fuentes compartidas del proyecto. No
se interpreta por sí sola como confirmación de que el cambio de
configuración ya se haya aplicado o integrado.

## 6. Estado actual

-   [x] Detectada la ausencia de `STATICFILES_DIRS`.
-   [x] Identificada la ubicación de los archivos estáticos.
-   [x] Documentado el ajuste propuesto.
-   [ ] Incorporar el ajuste en `config/settings.py`, coordinando su
    integración.
-   [ ] Ejecutar las comprobaciones de validación.
-   [ ] Revisar e integrar el cambio mediante el flujo Git del proyecto.
