# **CertiWatch — Documento de decisiones técnicas iniciales**

**Proyecto:** CertiWatch
**Tipo:** Aplicación web de gestión y monitorización de certificados digitales y dominios.
**Fecha:** 20 de diciembre de 2026
**Estado:** Propuesta de decisiones técnicas para aprobación del equipo.

---

## **1\. Objetivo del documento**

Este documento recoge las decisiones técnicas recomendadas para iniciar el desarrollo de CertiWatch.

Su finalidad es establecer una base común de trabajo para los tres integrantes del equipo, evitando incompatibilidades entre módulos y facilitando la integración de las diferentes funcionalidades.

Las decisiones aquí recogidas se basan en el enunciado del proyecto, el documento de definición de CertiWatch y la distribución de responsabilidades del equipo.

Se utilizará este documento como referencia durante la configuración inicial, el desarrollo, la integración y las pruebas de la aplicación.

## **2\. Stack tecnológico**

Se propone utilizar las siguientes tecnologías:

| Componente | Tecnología seleccionada |
| :---- | :---- |
| Lenguaje principal | Python |
| Framework backend | Django |
| Frontend | Django Templates, HTML, CSS, Bootstrap y JavaScript |
| Base de datos | PostgreSQL |
| ORM | Django ORM |
| Autenticación | Sistema de autenticación de Django |
| Comprobaciones TLS | Bibliotecas estándar de Python (`ssl` y `socket`) |
| Correo electrónico | Django Email \+ SMTP |
| Tests backend | Pytest \+ pytest-django |
| Tests frontend | Vitest |
| Tests E2E | Playwright |
| Control de versiones | Git \+ GitHub |
| Editor de código | Visual Studio Code (Fred y Xiomara), PyCharm (Bryan lo prefiere) |
| Asistente de programación IA | GitHub Copilot |
| Despliegue | Render |

Se mantiene una arquitectura monolítica basada en Django. El backend y la generación de páginas HTML estarán integrados en el mismo proyecto.

No se utilizará React ni se desarrollará una API REST independiente en la primera versión.

## **3\. Herramientas de desarrollo y Vibe Coding**

Se recomienda utilizar Visual Studio Code como editor común y GitHub Copilot como asistente de programación con IA.

La IA se utilizará como apoyo para:

* Generar código y estructuras iniciales.
* Implementar funcionalidades.
* Crear pruebas automatizadas.
* Detectar y resolver errores.
* Refactorizar código.
* Elaborar documentación técnica.

El equipo deberá revisar y comprender todo el código generado antes de integrarlo.

Se recomienda utilizar prompts específicos, dividir las tareas en funcionalidades pequeñas y documentar los prompts y las decisiones técnicas relevantes en `docs/ai-development.md`.

## **4\. Organización del repositorio GitHub**

Se propone crear un repositorio llamado `certiwatch`.

### **4.1. Configuración inicial**

* Repositorio privado durante el desarrollo.
* Acceso de escritura para los tres integrantes.
* Rama principal `main`.
* Rama de integración `develop`.
* Ramas temporales para funcionalidades.
* Integración de cambios mediante Pull Requests.
* Revisión del código por otro integrante antes de integrar los cambios.

### **4.2. Estrategia de ramas**

Se utilizará una estrategia basada en dos ramas permanentes y ramas temporales de funcionalidades.

| Rama | Finalidad |
| :---- | :---- |
| `main` | Contiene la versión estable y preparada para producción. |
| `develop` | Contiene la versión de integración de las funcionalidades. |
| `feature/*` | Ramas temporales para desarrollar funcionalidades concretas. |
| `fix/*` | Ramas temporales para corregir errores. |
| `docs/*` | Ramas temporales para cambios independientes de documentación. |

Ejemplos de ramas:

* `feature/accounts`
* `feature/domains`
* `feature/tls-checks`
* `feature/dashboard`
* `feature/notifications`
* `feature/scheduled-checks`

Las ramas temporales se crearán cuando sea necesario y se eliminarán después de integrar los cambios.

### **4.3. Flujo de trabajo**

El procedimiento habitual será:

1. Obtener la última versión de `develop`.
2. Crear una rama para la funcionalidad correspondiente.
3. Realizar los cambios necesarios.
4. Guardar los cambios mediante commits.
5. Subir la rama a GitHub.
6. Crear un Pull Request hacia `develop`.
7. Solicitar la revisión de otro integrante.
8. Ejecutar las pruebas correspondientes.
9. Integrar los cambios una vez aprobados.

No se realizarán desarrollos directamente sobre `main` ni `develop`.

Se recomienda proteger ambas ramas para exigir Pull Requests y revisiones antes de integrar cambios.

### **4.4. Convenciones de commits**

Se utilizará la convención **Conventional Commits** para mantener un historial de Git uniforme y fácilmente comprensible.

Formato:

```
tipo(ámbito): descripción del cambio
```

Los tipos se escribirán en inglés y seguirán las categorías establecidas en la normativa de idioma y comunicación de CertiWatch.

Las descripciones se redactarán en español.

Tipos principales:

* `feat`: nuevas funcionalidades.
* `fix`: correcciones.
* `test`: pruebas automatizadas.
* `docs`: documentación.
* `refactor`: refactorizaciones.
* `style`: cambios de formato.
* `perf`: mejoras de rendimiento.
* `build`: dependencias y herramientas de construcción.
* `ci`: integración continua.
* `chore`: mantenimiento general.

Ejemplos:

```
feat(domains): añadir modelo de dominios y sus pruebas
feat(certificates): implementar comprobaciones TLS
fix(notifications): evitar el envío de avisos duplicados
test(domains): ampliar las pruebas de validación
docs: actualizar las decisiones técnicas
refactor(accounts): simplificar la lógica de autenticación
```

El ámbito será opcional y se utilizará para identificar la aplicación o área afectada.

La descripción deberá ser breve, clara y redactada en español.

La normativa de idioma y comunicación del proyecto constituye la referencia complementaria de esta convención.

## **5\. Arquitectura y estructura del proyecto**

Se utilizará una arquitectura monolítica organizada en cuatro aplicaciones Django:

| Aplicación | Responsabilidad |
| :---- | :---- |
| `accounts` | Usuarios y autenticación. |
| `domains` | Registro y gestión de dominios. |
| `certificates` | Comprobaciones TLS, certificados e historial. |
| `notifications` | Alertas, correos electrónicos y automatización. |

### **5.1. Estructura de carpetas propuesta**

```
certiwatch/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── accounts/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   └── tests/
│
├── domains/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   └── tests/
│
├── certificates/
│   ├── models.py
│   ├── views.py
│   ├── services.py
│   ├── urls.py
│   ├── admin.py
│   └── tests/
│
├── notifications/
│   ├── models.py
│   ├── views.py
│   ├── services.py
│   ├── tasks.py
│   ├── urls.py
│   ├── admin.py
│   └── tests/
│
├── templates/
│   ├── base.html
│   ├── accounts/
│   ├── domains/
│   ├── certificates/
│   └── dashboard/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── docs/
│   ├── requirements.md
│   ├── architecture.md
│   ├── database.md
│   ├── testing.md
│   ├── deployment.md
│   └── ai-development.md
│
├── tests/
│   └── e2e/
│
├── manage.py
├── requirements.txt
├── package.json
├── .env.example
├── .gitignore
└── README.md
```

El fichero `package.json` se utilizará para gestionar las dependencias JavaScript y Vitest, sin introducir Node.js como backend.

## **6\. Modelo de usuario**

Se propone crear un modelo de usuario personalizado heredando de `AbstractUser`, manteniendo el sistema de autenticación integrado de Django.

```
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    pass
```

La configuración se realizará en `settings.py`:

```
AUTH_USER_MODEL = 'accounts.User'
```

Esta decisión permitirá ampliar el modelo en el futuro sin sustituir el sistema de autenticación de Django.

Inicialmente se mantendrán los campos proporcionados por `AbstractUser`, sin añadir información personalizada innecesaria.

**Importante:** el modelo personalizado deberá definirse antes de realizar las primeras migraciones de la base de datos.

## **7\. Modelo de datos propuesto**

Se mantendrán seis modelos principales:

1. User
2. Domain
3. Certificate
4. CertificateCheck
5. Notification
6. NotificationConfig

### **7.1. User**

Representa a los usuarios registrados.

Se utilizará el modelo personalizado basado en `AbstractUser`.

Responsable principal: Xiomara.

### **7.2. Domain**

Representa cada dominio o endpoint que un usuario desea supervisar.

#### **Campos del modelo**

| Campo | Tipo Django | Configuración | Descripción |
| :---- | :---- | :---- | :---- |
| `id` | BigAutoField | Clave primaria automática | Identificador. |
| `user` | ForeignKey | Relación con `settings.AUTH_USER_MODEL` | Usuario propietario. |
| `hostname` | CharField(253) | `DomainNameValidator` | Nombre del dominio. |
| `port` | PositiveIntegerField | Valor predeterminado 443 | Puerto de comprobación. |
| `is_active` | BooleanField | Valor predeterminado `True` | Estado de supervisión. |
| `created_at` | DateTimeField | `auto_now_add=True` | Fecha de registro. |
| `updated_at` | DateTimeField | `auto_now=True` | Fecha de última modificación. |

#### **Reglas del modelo**

1. Cada dominio pertenece a un usuario.
2. Un usuario no podrá registrar dos veces el mismo hostname y puerto.
3. Dos usuarios diferentes podrán registrar el mismo hostname y puerto.
4. El puerto predeterminado será el 443\.
5. El puerto deberá encontrarse entre 1 y 65535, ambos incluidos.
6. El hostname tendrá una longitud máxima de 253 caracteres.
7. El hostname deberá validarse mediante `DomainNameValidator`.
8. El hostname se normalizará a minúsculas antes de almacenarse.
9. La representación textual del modelo tendrá el formato `hostname:port`.

#### **Normalización del hostname**

El modelo implementará la normalización del hostname mediante un método específico.

La normalización se aplicará:

* Durante la ejecución de `save()`, antes de guardar el registro.
* Durante `clean()`, antes de ejecutar las validaciones del modelo.

De esta manera, los hostnames que únicamente se diferencien por el uso de mayúsculas y minúsculas se almacenarán normalizados.

La normalización no sustituye a la validación del hostname.

**Importante:** Django no ejecuta automáticamente `full_clean()` al llamar a `save()`. Por tanto, las validaciones del modelo deberán ejecutarse explícitamente o mediante los formularios y mecanismos de validación correspondientes.

#### **Restricciones de base de datos**

Se establecerá una restricción de unicidad compuesta sobre:

```
("user", "hostname", "port")
```

Nombre de la restricción:

```
unique_domain_user_hostname_port
```

Esta restricción garantiza que la base de datos no permita duplicados para un mismo usuario, hostname y puerto, incluso cuando los registros se creen sin pasar por la validación de formularios.

Los validadores del hostname y del rango de puertos son validaciones del modelo. No deben confundirse con restricciones `CHECK` de PostgreSQL.

#### **Puerto de comprobación y seguridad**

El puerto predeterminado será 443, correspondiente al servicio HTTPS habitual.

El modelo admitirá valores entre 1 y 65535 para permitir la configuración de distintos endpoints.

Esta capacidad del modelo no implica que todos los puertos estén autorizados para realizar comprobaciones TLS.

La política de seguridad de las conexiones deberá establecer las restricciones correspondientes. Inicialmente, se mantendrá el puerto 443 como puerto autorizado para las comprobaciones, salvo que una decisión técnica posterior justifique y documente otra configuración.

#### **Responsable principal**

Bryan Fabricio Paucar Alvarado.

&nbsp;

### **7.3. Certificate**

Representa la información del certificado actualmente detectado para un dominio.

Campos propuestos:

| Campo | Tipo Django | Descripción |
| :---- | :---- | :---- |
| `id` | BigAutoField | Identificador. |
| `domain` | OneToOneField | Dominio asociado. |
| `common_name` | CharField | Nombre común. |
| `issuer` | CharField | Emisor del certificado. |
| `valid_from` | DateTimeField | Inicio de validez. |
| `valid_until` | DateTimeField | Fecha de caducidad. |
| `fingerprint` | CharField | Huella digital del certificado. |
| `last_updated` | DateTimeField | Última actualización. |

La relación será de uno a uno porque inicialmente se almacenará un único certificado actual por dominio.

Cuando se detecte una renovación, se actualizará la información del certificado actual, conservando las comprobaciones anteriores.

La ausencia de un certificado actual deberá poder representarse cuando todavía no se haya obtenido información válida.

Responsable principal: Bryan.

### **7.4. CertificateCheck**

Almacena el historial de todas las comprobaciones realizadas.

Cada intento de comprobación generará un nuevo registro, incluso cuando se produzca un error de conexión.

Campos propuestos:

| Campo | Tipo Django | Descripción |
| :---- | :---- | :---- |
| `id` | BigAutoField | Identificador. |
| `domain` | ForeignKey | Dominio comprobado. |
| `checked_at` | DateTimeField | Fecha y hora de comprobación. |
| `status` | CharField | Resultado de la comprobación. |
| `common_name` | CharField, nullable | Nombre común detectado. |
| `issuer` | CharField, nullable | Emisor detectado. |
| `valid_from` | DateTimeField, nullable | Inicio de validez. |
| `valid_until` | DateTimeField, nullable | Fecha de caducidad. |
| `fingerprint` | CharField, nullable | Huella digital. |
| `error_message` | TextField, nullable | Información del error. |

Los datos del certificado serán opcionales porque una comprobación puede fallar antes de obtenerlos.

Los registros históricos no se sobrescribirán cuando se detecten nuevos certificados.

Responsable principal: Bryan.

### **7.5. Notification**

Registra los avisos generados y enviados por correo electrónico.

Campos propuestos:

| Campo | Tipo Django | Descripción |
| :---- | :---- | :---- |
| `id` | BigAutoField | Identificador. |
| `domain` | ForeignKey | Dominio asociado. |
| `check` | ForeignKey, nullable | Comprobación que originó el aviso. |
| `recipient_email` | EmailField | Destinatario. |
| `notification_type` | CharField | Tipo de aviso. |
| `fingerprint` | CharField | Huella del certificado asociado. |
| `status` | CharField | Estado del envío. |
| `sent_at` | DateTimeField, nullable | Fecha de envío. |
| `error_message` | TextField, nullable | Error de envío. |

Tipos de notificación propuestos:

* `30_days`
* `15_days`
* `7_days`
* `expired`

Estados del envío:

* `pending`
* `sent`
* `failed`

Se establecerá una restricción de unicidad para evitar avisos duplicados del mismo tipo, destinatario, dominio y certificado.

La huella digital permitirá distinguir los ciclos de notificación correspondientes a certificados diferentes.

Responsable principal: Fred.

### **7.6. NotificationConfig**

Almacena las preferencias de notificación de cada usuario.

Campos propuestos:

| Campo | Tipo Django | Descripción |
| :---- | :---- | :---- |
| `id` | BigAutoField | Identificador. |
| `user` | OneToOneField | Usuario asociado. |
| `email` | EmailField | Correo destinatario. |
| `enabled` | BooleanField | Activación de notificaciones. |
| `thresholds` | JSONField | Umbrales de aviso configurados. |

Ejemplo de configuración:

```
{
  "30": true,
  "15": true,
  "7": true,
  "0": true
}
```

Cada usuario tendrá inicialmente una única configuración de notificaciones.

Responsable principal: Fred.

## **8\. Relaciones entre los modelos**

Se proponen las siguientes relaciones:

| Relación | Cardinalidad |
| :---- | :---- |
| User → Domain | Uno a muchos. |
| User → NotificationConfig | Uno a uno. |
| Domain → Certificate | Uno a cero o uno. |
| Domain → CertificateCheck | Uno a muchos. |
| Domain → Notification | Uno a muchos. |
| CertificateCheck → Notification | Uno a muchos, relación opcional desde Notification. |

Consideraciones:

* `CertificateCheck` estará relacionado directamente con `Domain`, no con `Certificate`, para conservar el historial aunque cambie el certificado.
* `Certificate` representará únicamente el certificado actual.
* `Notification` permitirá identificar la comprobación que originó el aviso.
* Las consultas y modificaciones deberán respetar siempre la propiedad de los datos de cada usuario.

## **9\. Estados y clasificación de certificados**

Se distinguirán los estados del certificado de los resultados de las comprobaciones.

### **9.1. Estados del certificado**

| Estado | Valor interno | Significado |
| :---- | :---- | :---- |
| Válido | `valid` | Certificado válido con más de 30 días restantes. |
| Próximo a caducar | `expiring` | Certificado válido con 30 días o menos restantes. |
| Caducado | `expired` | Certificado cuya fecha de caducidad ya ha pasado. |
| No válido | `invalid` | Certificado que no supera la validación TLS por otro motivo. |
| Desconocido | `unknown` | Todavía no existe información suficiente. |

### **9.2. Resultados de las comprobaciones**

| Resultado | Valor interno | Significado |
| :---- | :---- | :---- |
| Correcta | `success` | Comprobación realizada correctamente. |
| Error de conexión | `connection_error` | No se pudo establecer la conexión. |
| Error de validación | `validation_error` | Falló la validación TLS por un motivo distinto de la caducidad. |
| Error de comprobación | `check_error` | Se produjo otro error durante el proceso. |

Una comprobación fallida no implicará automáticamente que el certificado esté caducado o no sea válido.

Se conservará el resultado del último intento y, cuando corresponda, el último estado conocido del certificado, diferenciándolo de la situación actual no verificada.

Los estados se implementarán mediante opciones controladas (`choices`) de Django para mantener valores consistentes.

## **10\. Reglas de caducidad y notificaciones**

Se utilizarán los siguientes umbrales iniciales:

| Días restantes | Clasificación | Notificación |
| :---- | :---- | :---- |
| Más de 30 | Válido | Ninguna. |
| 30 días | Próximo a caducar | Aviso de 30 días. |
| 15 días | Próximo a caducar | Aviso de 15 días. |
| 7 días | Próximo a caducar | Aviso de 7 días. |
| 0 o menos | Caducado | Aviso de caducidad. |

El sistema comprobará qué notificaciones se han enviado para evitar duplicados.

La fecha de caducidad se almacenará como fecha y hora y se calcularán los días restantes utilizando la hora actual, evitando depender de cálculos realizados únicamente en la interfaz.

## **11\. Seguridad y prevención de SSRF**

La funcionalidad de comprobación TLS deberá incorporar controles para impedir que los usuarios utilicen CertiWatch para conectarse a redes privadas o servicios internos.

Se proponen las siguientes medidas:

1. Validación del hostname introducido.
2. Restricción inicial del puerto de comprobación al 443\.
3. Resolución DNS del hostname.
4. Validación de todas las direcciones IP obtenidas.
5. Bloqueo de direcciones privadas, loopback, link-local, multicast, reservadas y no especificadas.
6. Control de direcciones IPv4 e IPv6.
7. Prevención de ataques DNS rebinding.
8. Conexión a la IP previamente validada, sin realizar una nueva resolución DNS no controlada.
9. Uso del hostname original para SNI y validación del certificado.
10. Establecimiento de tiempos máximos de conexión.
11. Limitación de solicitudes de comprobación.

Las comprobaciones manuales y automáticas utilizarán el mismo servicio centralizado de conexión segura.

Se tomará como referencia la guía de prevención SSRF de OWASP.

## **12\. Responsabilidades de desarrollo**

Se mantiene la distribución de responsabilidades definida inicialmente.

| Integrante | Responsabilidad principal |
| :---- | :---- |
| Bryan | Gestión de dominios, certificados, comprobaciones TLS e historial. |
| Xiomara | Usuarios, autenticación, frontend, dashboard y pruebas JavaScript. |
| Fred | Notificaciones, correos electrónicos y comprobaciones automáticas. |

Las decisiones sobre modelos, relaciones y contratos entre módulos serán compartidas.

Todos los integrantes participarán en:

* Configuración inicial.
* Revisión del modelo de datos.
* Integración de funcionalidades.
* Revisión de código.
* Pruebas de integración y E2E.
* Documentación.
* Despliegue.

## **13\. Estrategia de pruebas**

Se utilizarán tres niveles de pruebas:

### **13.1. Backend**

Pytest y pytest-django.

Se probarán:

* Modelos y relaciones.
* Validación de dominios.
* Comprobaciones TLS.
* Clasificación de certificados.
* Cálculo de días restantes.
* Generación de notificaciones.
* Prevención de duplicados.
* Protección de los datos de los usuarios.

### **13.2. Frontend**

Vitest.

Se probarán:

* Funciones auxiliares.
* Validaciones de formularios.
* Formato de fechas.
* Filtros.
* Cálculos y elementos de interfaz implementados en JavaScript.

### **13.3. End-to-End**

Playwright.

Se probarán los flujos principales:

* Registro.
* Inicio y cierre de sesión.
* Registro de dominios.
* Solicitud de comprobaciones.
* Consulta de resultados.
* Consulta del historial.
* Configuración de notificaciones.

Las pruebas que dependan de conexiones TLS externas o correo electrónico utilizarán mecanismos controlados para evitar dependencias de servicios externos inestables.

## **14\. Configuración y despliegue**

Se utilizará PostgreSQL tanto en el entorno de producción como en el desarrollo local.

La aplicación se desplegará en Render.

Se utilizarán variables de entorno para configurar:

* Clave secreta de Django.
* Modo DEBUG.
* Credenciales de PostgreSQL.
* Configuración SMTP.
* Parámetros necesarios para producción.

El repositorio incluirá un fichero `.env.example` sin secretos reales.

Las migraciones se ejecutarán de forma controlada durante el despliegue.

También deberá configurarse el mecanismo encargado de ejecutar las comprobaciones periódicas.

## **15\. Documentación técnica**

Se propone mantener los siguientes documentos dentro de `docs/`:

| Documento | Contenido |
| :---- | :---- |
| `requirements.md` | Requisitos funcionales y no funcionales. |
| `architecture.md` | Arquitectura y tecnologías. |
| `database.md` | Modelos, campos y relaciones. |
| `testing.md` | Estrategia y ejecución de pruebas. |
| `deployment.md` | Configuración y despliegue. |
| `ai-development.md` | Herramientas IA, prompts y decisiones de desarrollo. |

El `README.md` incluirá una descripción del proyecto, tecnologías utilizadas e instrucciones de instalación y ejecución local.

## **16\. Decisiones pendientes de validación**

Las propuestas anteriores constituyen la base técnica recomendada, pero algunos aspectos deberán concretarse antes de su implementación definitiva:

* Confirmación de las tecnologías y herramientas por parte de los tres integrantes.
* Confirmación del modelo personalizado de usuario.
* Validación del modelo de datos y sus relaciones.
* Definición de los campos definitivos.
* Decisión sobre la conservación de certificados históricos.
* Definición del comportamiento cuando una comprobación falla.
* Confirmación de la política de notificaciones.
* Definición de la frecuencia de comprobaciones automáticas.
* Elección del mecanismo de tareas programadas.
* Definición de la política de conservación del historial.
* Configuración final de seguridad y despliegue.

Los cambios que afecten a los modelos o a las relaciones deberán comunicarse y revisarse entre los tres integrantes antes de integrarse.

## **17\. Resumen de decisiones recomendadas**

| Área | Decisión |
| :---- | :---- |
| Arquitectura | Monolítica con Django. |
| Frontend | Django Templates \+ Bootstrap. |
| Base de datos | PostgreSQL. |
| Usuario | Modelo personalizado basado en AbstractUser. |
| Dominio | Modelo Domain. |
| Certificado actual | Modelo Certificate. |
| Historial | Modelo CertificateCheck. |
| Notificaciones | Modelo Notification. |
| Configuración de avisos | Modelo NotificationConfig. |
| Estados | valid, expiring, expired, invalid, unknown. |
| Puerto inicial | 443\. |
| Asistente IA | GitHub Copilot. |
| Editor | Visual Studio Code. PyCharm (Bryan) |
| Repositorio | GitHub. |
| Estrategia de ramas | main \+ develop \+ feature. |
| Integración | Pull Requests. |
| Testing | Pytest \+ Vitest \+ Playwright. |
| Despliegue | Render. |
| Seguridad | Validación de hostname, DNS e IP y prevención SSRF. |
| Punto adicional | Notificaciones automáticas por correo electrónico. |

---

**Fin del documento.**

**Nota:** Este documento recoge las decisiones técnicas recomendadas para iniciar CertiWatch.

&nbsp;