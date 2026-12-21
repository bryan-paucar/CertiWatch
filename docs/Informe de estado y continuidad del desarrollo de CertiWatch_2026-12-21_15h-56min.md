# **Informe de estado y continuidad del desarrollo de CertiWatch**

**Fecha:** 21 de diciembre de 2026  
**Hora:** 15:56 (Europe/Madrid, hora peninsular española)  
**Proyecto:** CertiWatch  
**Tipo de documento:** Estado del proyecto e instrucciones de continuidad  
**Destinatarios:** Bryan, Xiomara y Fred

---

## **1\. Objetivo del informe**

Este documento recoge el estado actual de CertiWatch y establece cómo pueden continuar Xiomara y Fred con sus respectivas responsabilidades mientras Bryan no esté disponible.

El objetivo es que el trabajo pueda avanzar en paralelo sin depender de la presencia de Bryan y, especialmente, sin introducir decisiones técnicas que contradigan la arquitectura y los criterios ya establecidos.

Las decisiones técnicas y de organización existentes siguen vigentes. Este informe no sustituye ni modifica esas fuentes.

## **2\. Estado general del proyecto**

CertiWatch se encuentra en la fase inicial de configuración del proyecto Django.

Se ha avanzado en la preparación del entorno de desarrollo, la conexión con PostgreSQL y la estructura inicial del repositorio. Todavía no se han comenzado a implementar las funcionalidades principales de gestión de dominios, comprobaciones TLS y notificaciones.

### **2.1. Configuración realizada**

| Elemento | Estado |
| :---- | :---- |
| Repositorio GitHub | Creado y utilizado |
| Proyecto Django | Creado |
| Entorno virtual `.venv` | Creado |
| Django 6.1.4 | Instalado |
| `psycopg2-binary` | Instalado |
| `python-dotenv` | Instalado |
| `pytest` | Instalado |
| `pytest-django` | Instalado |
| `requirements.txt` | Generado |
| Aplicación `accounts` | Creada |
| Aplicación `domains` | Creada |
| Aplicación `certificates` | Creada |
| Aplicación `notifications` | Creada |
| PostgreSQL 19 | Instalado |
| Base de datos `certiwatch` | Creada |
| Usuario de PostgreSQL `certiwatch_user` | Creado |
| Archivo `.env` | Creado y excluido de Git |
| Archivo `.env.example` | Creado |
| Archivo `.gitignore` | Creado |
| Configuración inicial de Django | Modificada |
| Modelo personalizado `accounts.User` | Creado |
| Comprobación `python manage.py check` | Correcta |
| Comprobación `python manage.py check --database default` | Correcta |
| Primer commit de configuración | Realizado |
| Rama `feature/project-setup` | Publicada en GitHub |

### **2.2. Configuración pendiente**

Todavía queda por realizar:

1. Ejecutar `makemigrations accounts`.  
2. Revisar la migración inicial del modelo personalizado `User`.  
3. Ejecutar `python manage.py migrate`.  
4. Comprobar que las migraciones se han aplicado correctamente.  
5. Verificar el funcionamiento de la conexión y las tablas en PostgreSQL.  
6. Integrar la configuración inicial en `develop` mediante el flujo de Pull Request establecido.

**Importante:** no se deben ejecutar migraciones de los demás modelos hasta que la migración inicial del usuario personalizado esté correctamente generada e integrada.

### **2.3. Estado del código funcional**

Todavía no están implementados:

* Registro e inicio de sesión funcionales.  
* Dashboard.  
* Gestión de dominios.  
* Comprobaciones TLS.  
* Almacenamiento del certificado actual.  
* Historial de comprobaciones.  
* Envío funcional de notificaciones.  
* Automatización periódica.  
* Pruebas funcionales de los módulos.

Por tanto, el proyecto tiene preparada su base técnica inicial, pero todavía no dispone de las funcionalidades principales.

---

## **3\. Decisiones técnicas que todos deben respetar**

Antes de comenzar cualquier tarea, los integrantes deberán consultar las fuentes correspondientes.

### **3.1. Arquitectura y tecnologías**

Se mantiene lo siguiente:

* Arquitectura monolítica con Django.  
* Python como lenguaje principal.  
* Django Templates para generar las páginas HTML.  
* HTML, CSS, Bootstrap y JavaScript para el frontend.  
* PostgreSQL como base de datos.  
* Django ORM para las operaciones con la base de datos.  
* Sistema de autenticación integrado de Django.  
* `ssl` y `socket` de Python para las comprobaciones TLS.  
* Django Email y SMTP para los correos.  
* Pytest y pytest-django para las pruebas backend.  
* Vitest para las pruebas JavaScript.  
* Playwright para las pruebas E2E.  
* Git y GitHub para el control de versiones.  
* Render como plataforma prevista de despliegue.

No se introducirán React, una API REST independiente ni otro backend.

**Documento de referencia:** `CERTIWATCH_DEFINICION_PROYECTO.md` y `technical-decisions.md`.

### **3.2. Aplicaciones Django**

La estructura funcional está organizada en cuatro aplicaciones:

| Aplicación | Responsabilidad |
| :---- | :---- |
| `accounts` | Usuarios y autenticación. |
| `domains` | Registro y gestión de dominios. |
| `certificates` | Comprobaciones TLS, certificados e historial. |
| `notifications` | Alertas, correos y automatización. |

La estructura general también contempla:

* `templates/` para las plantillas comunes.  
* `static/` para CSS, JavaScript e imágenes.  
* `docs/` para documentación.  
* `tests/e2e/` para pruebas End-to-End.

**Documento de referencia:** apartado 5 de `technical-decisions.md`.

### **3.3. Modelos de datos**

El diseño técnico ya contempla seis modelos principales:

1. `User`  
2. `Domain`  
3. `Certificate`  
4. `CertificateCheck`  
5. `Notification`  
6. `NotificationConfig`

Sus campos, relaciones, estados y restricciones están descritos en `technical-decisions.md`.

No se deben crear modelos alternativos ni cambiar sus relaciones por iniciativa individual.

En particular:

* `User` será un modelo personalizado basado en `AbstractUser`.  
* `Domain` pertenecerá a un usuario.  
* `Certificate` representará el certificado actual de un dominio.  
* `CertificateCheck` conservará el historial de comprobaciones.  
* `Notification` registrará los avisos generados y enviados.  
* `NotificationConfig` almacenará las preferencias de notificación de cada usuario.

La implementación de los modelos y sus migraciones deberá seguir la secuencia de integración establecida.

**Documento de referencia:** apartados 6, 7 y 8 de `technical-decisions.md`.

### **3.4. Reglas de notificación**

Los umbrales establecidos son:

* 30 días antes de caducar.  
* 15 días antes de caducar.  
* 7 días antes de caducar.  
* Cuando el certificado haya caducado.

Se deberá evitar el envío duplicado de una misma notificación.

Los fallos de conexión no se deberán interpretar automáticamente como certificados caducados.

**Documentos de referencia:** `CERTIWATCH_DEFINICION_PROYECTO.md` y `technical-decisions.md`.

---

## **4\. Instrucciones para Xiomara**

**Responsabilidad:** frontend, usuarios e interfaz.

Xiomara puede avanzar sin esperar a que Bryan termine las migraciones, siempre que se limite inicialmente a los elementos que no necesitan consultar ni modificar la base de datos.

### **4.1. Tarea prioritaria: estructura de plantillas**

Preparar la estructura visual común de CertiWatch.

Se utilizará la siguiente organización:

```
templates/
├── base.html
├── accounts/
│   ├── login.html
│   └── register.html
├── dashboard/
│   └── dashboard.html
├── domains/
└── certificates/
```

También se utilizarán los directorios estáticos:

```
static/
├── css/
│   └── styles.css
├── js/
└── images/
```

### **4.2. Qué debe implementar**

**Primera tarea: `base.html`**

Crear la plantilla principal de la aplicación.

Debe incluir:

* Estructura HTML común.  
* Configuración de Bootstrap.  
* Barra de navegación.  
* Zona principal de contenido.  
* Espacio para mensajes de Django.  
* Inclusión de CSS y JavaScript.  
* Bloques de Django Templates para que las demás páginas puedan extenderla.

**Segunda tarea: registro e inicio de sesión**

Preparar las plantillas visuales:

* `templates/accounts/login.html`  
* `templates/accounts/register.html`

Los formularios deberán mantener una presentación coherente con Bootstrap y con la identidad visual de CertiWatch.

**Tercera tarea: dashboard**

Preparar la estructura visual del dashboard, aunque todavía no existan datos reales.

Debe contemplar espacios para:

* Número de dominios supervisados.  
* Certificados válidos.  
* Certificados próximos a caducar.  
* Certificados caducados.  
* Listado de dominios.  
* Información de la última comprobación.

Los datos serán provisionales únicamente para diseñar la interfaz. No se deben presentar como datos reales.

### **4.3. Qué debe evitar por ahora**

Hasta que se defina e integre el contrato de vistas y URLs:

* No debe inventar nombres definitivos de rutas.  
* No debe crear una API independiente.  
* No debe implementar consultas a modelos que todavía no están integrados.  
* No debe modificar `accounts/models.py` ni sustituir el modelo `User`.  
* No debe cambiar la configuración general de Django.  
* No debe crear migraciones.

La definición de URLs, vistas y contratos de integración será establecida por la dirección técnica del proyecto.

### **4.4. Resultado esperado**

Cuando termine esta fase deberá existir una estructura visual coherente, reutilizable y preparada para conectarse posteriormente con las vistas de Django.

Deberá comprobar que las plantillas extienden correctamente `base.html` y que Bootstrap y los archivos estáticos se cargan correctamente.

**Fuentes que debe consultar:**

* `CERTIWATCH_DEFINICION_PROYECTO.md`  
* `technical-decisions.md`  
* `Distribución_trabajo_CertiWatch.md`  
* `Criterios_de_direccion_tecnica_y_gestion_del_desarrollo_CertiWatch_2026-12-21.md`

---

## **5\. Instrucciones para Fred**

**Responsabilidad:** automatización y notificaciones.

Fred también puede comenzar sin esperar a que Bryan termine las migraciones.

La prioridad inicial será preparar el servicio de correo y sus pruebas, evitando depender todavía de los modelos que necesitan integrarse en PostgreSQL.

### **5.1. Tarea prioritaria: servicio de correo**

Preparar la lógica de envío de correos dentro de:

```
notifications/
├── services.py
└── tests/
```

El servicio deberá utilizar el sistema de correo electrónico de Django.

La configuración inicial del proyecto utiliza el backend de consola para desarrollo. Esto permitirá comprobar los mensajes sin necesitar todavía una cuenta SMTP real.

El servicio deberá estar preparado para recibir información como:

* Destinatario.  
* Asunto.  
* Contenido del mensaje.  
* Datos del dominio.  
* Fecha de caducidad del certificado.  
* Tipo de aviso.

Los correos deberán poder adaptarse a los cuatro umbrales establecidos.

### **5.2. Pruebas del servicio**

Preparar pruebas para comprobar:

* Que se puede generar un correo.  
* Que se utiliza el destinatario indicado.  
* Que el asunto y el contenido son correctos.  
* Que los datos del dominio y la fecha de caducidad se incluyen correctamente.  
* Que se gestionan los errores de envío.

Las pruebas no deberán necesitar credenciales SMTP reales.

### **5.3. Preparación de la automatización**

Fred puede estudiar y documentar cómo se ejecutarán las comprobaciones periódicas y cómo se determinarán los avisos que corresponden a cada certificado.

Debe tener en cuenta:

* Los umbrales de 30, 15 y 7 días.  
* La notificación de certificados caducados.  
* La configuración individual de cada usuario.  
* La prevención de notificaciones duplicadas.  
* El registro de los envíos y sus resultados.

La elección e implementación del mecanismo definitivo de planificación periódica se realizará siguiendo la revisión técnica correspondiente. No se debe introducir una dependencia de automatización adicional por iniciativa propia.

### **5.4. Qué debe evitar por ahora**

Hasta que se integre la migración inicial y se cierre la implementación de los modelos:

* No debe crear modelos alternativos.  
* No debe cambiar las relaciones definidas para `Notification` y `NotificationConfig`.  
* No debe crear migraciones de forma independiente.  
* No debe implementar una estructura de notificaciones distinta de la documentada.  
* No debe introducir otro sistema de correo.  
* No debe modificar la configuración general de Django sin una indicación técnica.

Los modelos `Notification` y `NotificationConfig` ya están diseñados en `technical-decisions.md`. Su implementación deberá respetar esa definición.

### **5.5. Resultado esperado**

Al terminar esta fase deberá existir un servicio de correo reutilizable y probado, preparado para conectarse con los modelos y la lógica de certificados.

**Fuentes que debe consultar:**

* `CERTIWATCH_DEFINICION_PROYECTO.md`  
* `technical-decisions.md`  
* `Distribución_trabajo_CertiWatch.md`  
* `Criterios_de_direccion_tecnica_y_gestion_del_desarrollo_CertiWatch_2026-12-21.md`

---

## **6\. Organización del trabajo mientras Bryan no está disponible**

Los integrantes pueden avanzar de forma independiente en sus tareas, pero deberán respetar el flujo de Git establecido.

### **6.1. Ramas de trabajo**

Se utilizarán:

* `main`: versión estable.  
* `develop`: rama de integración.  
* `feature/*`: ramas de funcionalidades.  
* `fix/*`: ramas de correcciones.  
* `docs/*`: cambios de documentación.

No se trabajará directamente sobre `main` ni `develop`.

### **6.2. Precaución con la rama actual**

La configuración inicial se encuentra publicada en `feature/project-setup`.

Antes de crear nuevas ramas, Xiomara y Fred deberán comprobar si ese trabajo ya está integrado en `develop`.

Si todavía no está integrado, no deberán partir de una versión antigua de `develop` que carezca de la configuración inicial.

Podrán preparar sus cambios localmente tomando como referencia la rama de configuración, pero no deberán integrar cambios ni abrir Pull Requests hacia una base incorrecta. La integración deberá seguir el flujo establecido una vez que la configuración inicial esté disponible en `develop`.

### **6.3. Commits**

Los commits deberán describir claramente el trabajo realizado.

Ejemplos:

```
feat: add base template
feat: create login and register templates
feat: implement email service
test: add notification email tests
```

### **6.4. Pull Requests**

Los cambios se integrarán mediante Pull Requests, con revisión y pruebas.

No se deberán incorporar cambios que modifiquen decisiones arquitectónicas sin revisión técnica previa.

---

## **7\. Qué queda pendiente de Bryan**

Cuando Bryan vuelva a estar disponible, deberá continuar con la configuración de la base de datos y el backend principal.

Su siguiente secuencia de trabajo es:

1. Ejecutar `python manage.py makemigrations accounts`.  
2. Revisar la migración `accounts/migrations/0001_initial.py`.  
3. Ejecutar `python manage.py migrate`.  
4. Ejecutar `python manage.py showmigrations`.  
5. Comprobar las tablas generadas en PostgreSQL.  
6. Integrar la configuración inicial en `develop`.  
7. Continuar con la implementación de `Domain`, `Certificate` y `CertificateCheck`.  
8. Implementar las comprobaciones TLS y el historial.

No debe repetir la instalación de Python, Django, dependencias o PostgreSQL si el entorno ya está correctamente preparado.

---

## **8\. Dirección técnica y resolución de dudas**

La dirección técnica del proyecto seguirá siendo unificada.

El asistente será responsable de:

* Consultar las fuentes existentes antes de dar instrucciones.  
* Identificar las decisiones técnicas que afectan a cada tarea.  
* Indicar a cada integrante dónde están documentadas.  
* Definir los contratos entre módulos.  
* Resolver las cuestiones de diseño que todavía estén pendientes.  
* Revisar las propuestas de modificación.  
* Evitar instrucciones contradictorias.  
* Mantener la coherencia entre backend, frontend y notificaciones.

Los integrantes podrán plantear dudas, detectar problemas y proponer alternativas.

Sin embargo, no deberán modificar unilateralmente las decisiones aprobadas.

Si aparece una cuestión que no está definida, deberán comunicarla antes de implementar una solución que pueda afectar a otros módulos.

La referencia principal para esta forma de trabajo es:

`Criterios_de_direccion_tecnica_y_gestion_del_desarrollo_CertiWatch_2026-12-21.md`

---

## **9\. Resumen de prioridades**

| Integrante | Puede comenzar ahora | Debe esperar |
| :---- | :---- | :---- |
| Xiomara | `base.html`, estructura de plantillas, CSS, Bootstrap y maquetación de pantallas. | Contratos definitivos de URLs, vistas e integración con datos reales. |
| Fred | Servicio de correo, plantillas de correo y pruebas independientes de la base de datos. | Integración de modelos, migraciones y automatización definitiva. |
| Bryan | — | Retomar la migración inicial y continuar con los modelos y el backend al regresar. |

## **10\. Criterio final**

La ausencia temporal de Bryan no debe detener todo el desarrollo.

Xiomara y Fred pueden avanzar en las partes que no dependen de la configuración pendiente de la base de datos. Sus tareas deben prepararse de forma que puedan integrarse posteriormente sin rehacer el trabajo.

Se priorizará el avance independiente, pero manteniendo una arquitectura común y respetando todas las decisiones documentadas.

No se crearán soluciones alternativas por falta de coordinación ni se interpretará una tarea pendiente de implementación como una decisión técnica todavía pendiente de diseño.

**Estado del proyecto en el momento de emisión del informe:** configuración inicial de Django y PostgreSQL preparada parcialmente; migraciones iniciales pendientes; frontend y notificaciones listos para comenzar sus primeras tareas independientes.

&nbsp;