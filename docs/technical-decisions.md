# **CertiWatch — Documento de decisiones técnicas**

**Proyecto:** CertiWatch  
**Tipo:** Documento de arquitectura y decisiones técnicas.  
**Fecha de creación:** 20 de diciembre de 2026  
**Última revisión:** 23 de diciembre de 2026  
**Estado:** Definición técnica vigente.

---

## **1\. Objetivo del documento**

Este documento establece las decisiones técnicas que rigen el desarrollo de CertiWatch.

Su finalidad es definir una arquitectura común, establecer los criterios de implementación y evitar incompatibilidades entre los diferentes módulos de la aplicación.

Recoge las tecnologías, herramientas, estructura del proyecto, modelos de datos, relaciones, reglas de negocio, medidas de seguridad y procedimientos técnicos que deberán respetarse durante el desarrollo.

Este documento constituye la referencia técnica principal para la implementación de CertiWatch.

Todas las funcionalidades deberán desarrollarse siguiendo las decisiones aquí establecidas. Cualquier modificación técnica deberá estar justificada y reflejarse en la documentación correspondiente.

## **2\. Stack tecnológico**

CertiWatch utilizará las siguientes tecnologías:

| Componente | Tecnología |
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
| Editor de código | Visual Studio Code (Fred y Xiomara), PyCharm (Bryan) |
| Asistente de programación IA | GitHub Copilot |
| Despliegue | Render |

La aplicación utilizará una arquitectura monolítica basada en Django. El backend y la generación de páginas HTML estarán integrados en el mismo proyecto.

No se utilizará React ni se desarrollará una API REST independiente en la primera versión.

## **3\. Herramientas de desarrollo y Vibe Coding**

Se utilizará GitHub Copilot como asistente de programación con IA.

La inteligencia artificial se utilizará como apoyo para:

* Generar código y estructuras iniciales.  
* Implementar funcionalidades.  
* Crear pruebas automatizadas.  
* Detectar y resolver errores.  
* Refactorizar código.  
* Analizar código existente.  
* Elaborar documentación técnica.

El código generado deberá comprenderse, revisarse y probarse antes de integrarse.

El desarrollo se realizará mediante tareas concretas y progresivas, utilizando instrucciones específicas para evitar modificaciones fuera del alcance autorizado.

Se utilizarán prompts específicos, se dividirán las funcionalidades en tareas pequeñas y se documentarán los prompts y las decisiones técnicas relevantes en `docs/ai-development.md`.

La dirección técnica establecerá los criterios de arquitectura, implementación e integración. Los integrantes desarrollarán las funcionalidades asignadas siguiendo esos criterios.

## **4\. Organización del repositorio GitHub**

El repositorio del proyecto se denomina `CertiWatch`.

### **4.1. Configuración inicial**

El repositorio utiliza:

* Repositorio privado durante el desarrollo.  
* Acceso de escritura para los tres integrantes.  
* Rama principal `main`.  
* Rama de integración `develop`.  
* Ramas temporales para funcionalidades.  
* Integración de cambios mediante Pull Requests.  
* Revisión del código antes de integrar los cambios.

### **4.2. Estrategia de ramas**

Se utilizará una estrategia basada en dos ramas permanentes y ramas temporales.

| Rama | Finalidad |
| :---- | :---- |
| `main` | Contiene la versión estable y preparada para producción. |
| `develop` | Contiene la versión de integración de las funcionalidades. |
| `feature/*` | Ramas temporales para desarrollar funcionalidades concretas. |
| `fix/*` | Ramas temporales para corregir errores. |
| `docs/*` | Ramas temporales para cambios independientes de documentación. |

Ejemplos:

* `feature/accounts`  
* `feature/domains`  
* `feature/tls-checks`  
* `feature/dashboard`  
* `feature/notifications`  
* `feature/scheduled-checks`

Las ramas temporales se crearán desde `develop` y se eliminarán después de integrar los cambios.

### **4.3. Flujo de trabajo**

El procedimiento de integración será:

1. Obtener la última versión de `develop`.  
2. Crear una rama para la tarea correspondiente.  
3. Realizar exclusivamente los cambios autorizados.  
4. Guardar los cambios mediante commits.  
5. Subir la rama a GitHub.  
6. Crear un Pull Request hacia `develop`.  
7. Realizar la revisión correspondiente.  
8. Ejecutar las pruebas necesarias.  
9. Integrar los cambios cuando se cumplan los criterios establecidos.

No se realizarán desarrollos directamente sobre `main` ni `develop`.

Las ramas permanentes estarán protegidas para evitar modificaciones directas y mantener un historial de integración controlado.

### **4.4. Convenciones de commits**

Se utilizará **Conventional Commits**.

Formato:

```
tipo(ámbito): descripción del cambio
```

Los tipos se escribirán en inglés y las descripciones en español.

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
docs: actualizar decisiones técnicas
refactor(accounts): simplificar la lógica de autenticación
```

El ámbito será opcional y permitirá identificar la aplicación o área afectada.

La descripción será breve, clara y estará redactada en español.

## **5\. Arquitectura y estructura del proyecto**

CertiWatch utilizará una arquitectura monolítica organizada en cuatro aplicaciones Django:

| Aplicación | Responsabilidad |
| :---- | :---- |
| `accounts` | Usuarios y autenticación. |
| `domains` | Registro y gestión de dominios. |
| `certificates` | Comprobaciones TLS, certificados e historial. |
| `notifications` | Alertas, correos electrónicos y automatización. |

### **5.1. Estructura de carpetas**

La estructura de referencia será:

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

El fichero `package.json` gestionará las dependencias JavaScript y Vitest, sin introducir Node.js como backend.

## **6\. Modelo de usuario**

Se utilizará un modelo de usuario personalizado heredando de `AbstractUser`, manteniendo el sistema de autenticación integrado de Django.

Implementación:

```
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    pass
```

La configuración se realizará en `settings.py`:

```
AUTH_USER_MODEL = 'accounts.User'
```

Esta decisión permite ampliar el modelo en el futuro sin sustituir el sistema de autenticación de Django.

Inicialmente se mantendrán los campos proporcionados por `AbstractUser`, sin añadir información personalizada innecesaria.

**Importante:** el modelo personalizado debe definirse antes de realizar las primeras migraciones de la base de datos.

## **7\. Modelo de datos**

CertiWatch utilizará seis modelos principales:

1. `User`  
2. `Domain`  
3. `Certificate`  
4. `CertificateCheck`  
5. `Notification`  
6. `NotificationConfig`

### **7.1. User**

Representa a los usuarios registrados.

Se utilizará el modelo personalizado basado en `AbstractUser`.

Responsable de implementación: Xiomara.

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
4. El puerto predeterminado será 443\.  
5. El puerto deberá encontrarse entre 1 y 65535, ambos incluidos.  
6. El hostname tendrá una longitud máxima de 253 caracteres.  
7. El hostname se validará mediante `DomainNameValidator`.  
8. El hostname se normalizará a minúsculas antes de almacenarse.  
9. La representación textual del modelo tendrá el formato `hostname:port`.

#### **Normalización del hostname**

El modelo implementará la normalización del hostname mediante un método específico.

La normalización se aplicará:

* Durante la ejecución de `save()`, antes de guardar el registro.  
* Durante `clean()`, antes de ejecutar las validaciones del modelo.

Los hostnames que únicamente se diferencien por el uso de mayúsculas y minúsculas se almacenarán normalizados.

La normalización no sustituye a la validación del hostname.

**Importante:** Django no ejecuta automáticamente `full_clean()` al llamar a `save()`. Las validaciones deberán ejecutarse explícitamente o mediante los formularios y mecanismos de validación correspondientes.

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

El puerto predeterminado será 443\.

El modelo admitirá valores entre 1 y 65535 para permitir la configuración de distintos endpoints.

Esta capacidad del modelo no implica que todos los puertos estén autorizados para realizar comprobaciones TLS.

Inicialmente, las comprobaciones utilizarán el puerto 443 como puerto autorizado. Cualquier ampliación de esta política deberá quedar definida y documentada antes de su implementación.

Responsable de implementación: Bryan.

### **7.3. Certificate**

Representa la información del certificado actualmente detectado para un dominio.

Cada dominio podrá tener como máximo un registro de certificado actual. Este registro contendrá la información conocida más reciente del certificado obtenido mediante una comprobación satisfactoria.

#### **Campos del modelo**

| Campo | Tipo Django | Configuración | Descripción |
| :---- | :---- | :---- | :---- |
| `id` | BigAutoField | Clave primaria automática | Identificador. |
| `domain` | OneToOneField | Relación con `Domain`, `on_delete=CASCADE`, `related_name="certificate"` | Dominio asociado. |
| `common_name` | CharField(253) | `max_length=253` | Nombre común del certificado. |
| `issuer` | CharField(512) | `max_length=512` | Emisor del certificado. |
| `valid_from` | DateTimeField | Obligatorio | Inicio de validez del certificado. |
| `valid_until` | DateTimeField | Obligatorio | Fecha y hora de caducidad. |
| `fingerprint` | CharField(64) | `max_length=64` | Huella digital SHA-256 del certificado, expresada en hexadecimal. |
| `status` | CharField(10) | `max_length=10`, `choices` con los estados definidos en el apartado 9 y valor predeterminado `unknown` | Estado conocido del certificado. |
| `last_updated` | DateTimeField | `auto_now=True` | Fecha y hora de la última actualización del registro. |

#### **Reglas del modelo**

1. La relación entre `Domain` y `Certificate` será de uno a uno.  
2. Un dominio podrá no tener todavía un registro de certificado asociado.  
3. Cuando exista un registro, representará el certificado actual conocido para ese dominio.  
4. Cuando una comprobación obtenga correctamente la información de un certificado, se actualizarán los datos del registro actual o se creará uno nuevo si todavía no existe.  
5. Cuando se detecte una renovación, se actualizará el registro actual con los datos del nuevo certificado.  
6. Las comprobaciones anteriores no se modificarán ni se eliminarán por una renovación.  
7. Un error de conexión o de comprobación no sobrescribirá los datos del último certificado conocido.  
8. El estado del certificado se almacenará mediante las opciones controladas definidas en el apartado 9\.

La ausencia de un registro `Certificate` asociado a un dominio representa que todavía no se dispone de información de un certificado actual almacenada.

El estado `unknown` se utilizará cuando exista un registro cuyo estado no pueda determinarse con la información disponible. No sustituye a la ausencia de un registro de certificado.

Responsable de implementación: Bryan.

### **7.4. CertificateCheck**

Almacena el historial de todas las comprobaciones realizadas sobre un dominio.

Cada intento de comprobación generará un nuevo registro, incluso cuando se produzca un error de conexión o no se pueda obtener información del certificado.

Los registros históricos serán independientes del modelo `Certificate`, de manera que la renovación del certificado actual no altere las comprobaciones anteriores.

#### **Campos del modelo**

| Campo | Tipo Django | Configuración | Descripción |
| :---- | :---- | :---- | :---- |
| `id` | BigAutoField | Clave primaria automática | Identificador. |
| `domain` | ForeignKey | Relación con `Domain`, `on_delete=CASCADE`, `related_name="certificate_checks"` | Dominio comprobado. |
| `checked_at` | DateTimeField | `auto_now_add=True` | Fecha y hora de la comprobación. |
| `status` | CharField(20) | `max_length=20`, `choices` con los resultados definidos en el apartado 9 | Resultado del intento de comprobación. |
| `certificate_status` | CharField(10) | `max_length=10`, `choices` con los estados del certificado, `null=True`, `blank=True` | Estado del certificado detectado durante ese intento, cuando exista información suficiente. |
| `common_name` | CharField(253) | `max_length=253`, `null=True`, `blank=True` | Nombre común detectado. |
| `issuer` | CharField(512) | `max_length=512`, `null=True`, `blank=True` | Emisor detectado. |
| `valid_from` | DateTimeField | `null=True`, `blank=True` | Inicio de validez del certificado detectado. |
| `valid_until` | DateTimeField | `null=True`, `blank=True` | Fecha y hora de caducidad detectada. |
| `fingerprint` | CharField(64) | `max_length=64`, `null=True`, `blank=True` | Huella digital SHA-256 del certificado detectado, expresada en hexadecimal. |
| `error_message` | TextField | `null=True`, `blank=True` | Información descriptiva del error producido, cuando corresponda. |

#### **Reglas del modelo**

1. Cada comprobación pertenecerá directamente a un dominio.  
2. Cada intento generará un nuevo registro histórico.  
3. El resultado de la comprobación se almacenará en `status`.  
4. El estado del certificado detectado durante ese intento se almacenará en `certificate_status`, cuando pueda determinarse.  
5. Los datos del certificado serán opcionales porque una comprobación puede fallar antes de obtenerlos.  
6. El campo `error_message` conservará información sobre los errores producidos.  
7. Los registros históricos no se sobrescribirán cuando se detecten nuevos certificados.  
8. El modelo no tendrá una relación directa con `Certificate`: estará relacionado con `Domain` para mantener el historial independientemente de las renovaciones.  
9. Los registros se ordenarán desde la comprobación más reciente a la más antigua, utilizando el identificador como criterio secundario cuando las fechas coincidan.

Configuración de ordenación:

```
ordering = ["-checked_at", "-id"]
```

#### **Comportamiento ante comprobaciones satisfactorias y fallidas**

* Una comprobación satisfactoria registrará el resultado y los datos del certificado obtenidos.  
* Cuando se obtenga correctamente la información del certificado, se actualizará el registro `Certificate` actual o se creará si no existe.  
* Una comprobación fallida también generará un registro `CertificateCheck`.  
* Si la comprobación falla antes de obtener los datos del certificado, los campos correspondientes permanecerán vacíos.  
* Un fallo de conexión no se interpretará automáticamente como un certificado caducado o no válido.  
* Una comprobación fallida no sobrescribirá la información del último certificado conocido en `Certificate`.

De esta forma se conservará el historial completo de intentos y se evitará confundir la imposibilidad de verificar un dominio con el estado real de su certificado.

Responsable de implementación: Bryan.

### **7.5. Notification**

Registra los avisos generados y enviados por correo electrónico.

#### **Campos del modelo**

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

Tipos de notificación:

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

Responsable de implementación: Fred.

### **7.6. NotificationConfig**

Almacena las preferencias de notificación de cada usuario.

#### **Campos del modelo**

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

Responsable de implementación: Fred.

## **8\. Relaciones entre los modelos**

Se utilizarán las siguientes relaciones:

| Relación | Cardinalidad | Configuración y comportamiento |
| :---- | :---- | :---- |
| User → Domain | Uno a muchos | Cada dominio pertenece a un usuario. |
| User → NotificationConfig | Uno a uno | Cada usuario tendrá como máximo una configuración de notificaciones. |
| Domain → Certificate | Uno a cero o uno | Un dominio podrá no tener certificado almacenado o tener un único certificado actual. |
| Domain → CertificateCheck | Uno a muchos | Cada dominio podrá tener múltiples comprobaciones históricas. |
| Domain → Notification | Uno a muchos | Cada dominio podrá tener múltiples notificaciones. |
| CertificateCheck → Notification | Uno a muchos | Una comprobación podrá estar asociada a varias notificaciones; la relación desde `Notification` será opcional. |

Consideraciones:

* `CertificateCheck` estará relacionado directamente con `Domain`, no con `Certificate`, para conservar el historial aunque cambie el certificado.  
* `Certificate` representará únicamente el certificado actual conocido para el dominio.  
* La relación `Domain`–`Certificate` será de uno a uno y permitirá que todavía no exista un certificado asociado.  
* La relación `Domain`–`CertificateCheck` permitirá conservar todas las comprobaciones realizadas.  
* `Notification` permitirá identificar la comprobación que originó el aviso cuando corresponda.  
* Las consultas y modificaciones respetarán siempre la propiedad de los datos de cada usuario.  
* La eliminación de un dominio eliminará sus registros dependientes de `Certificate` y `CertificateCheck` mediante las relaciones configuradas con `on_delete=CASCADE`. El comportamiento de las notificaciones respetará la configuración concreta de su relación.

## **9\. Estados y clasificación de certificados**

Se distinguirán los estados del certificado de los resultados de las comprobaciones.

El estado de un certificado describe la situación conocida del certificado, mientras que el resultado de una comprobación describe si el sistema pudo realizar correctamente el intento de verificación.

### **9.1. Estados del certificado**

| Estado | Valor interno | Significado |
| :---- | :---- | :---- |
| Válido | `valid` | Certificado válido con más de 30 días restantes. |
| Próximo a caducar | `expiring` | Certificado válido con 30 días o menos restantes. |
| Caducado | `expired` | Certificado cuya fecha de caducidad ya ha pasado. |
| No válido | `invalid` | Certificado que no supera la validación TLS por otro motivo. |
| Desconocido | `unknown` | Existe información insuficiente para determinar el estado del certificado. |

Criterios de clasificación:

* `valid`: el certificado ha superado la validación correspondiente y quedan más de 30 días hasta su caducidad.  
* `expiring`: el certificado ha superado la validación correspondiente y quedan 30 días o menos hasta su caducidad, siempre que todavía no haya caducado.  
* `expired`: la fecha y hora de caducidad del certificado ya han pasado.  
* `invalid`: el certificado presenta un problema de validación TLS distinto de la caducidad.  
* `unknown`: no existe información suficiente para determinar el estado.

Los estados se almacenarán en el campo `Certificate.status`.

En el historial de comprobaciones se conservará el estado detectado en cada intento mediante `CertificateCheck.certificate_status`, cuando exista información suficiente para determinarlo.

### **9.2. Resultados de las comprobaciones**

| Resultado | Valor interno | Significado |
| :---- | :---- | :---- |
| Correcta | `success` | Comprobación realizada correctamente. |
| Error de conexión | `connection_error` | No se pudo establecer la conexión. |
| Error de validación | `validation_error` | Falló la validación TLS por un motivo distinto de la caducidad. |
| Error de comprobación | `check_error` | Se produjo otro error durante el proceso. |

El resultado de cada intento se almacenará en el campo `CertificateCheck.status`.

### **9.3. Comportamiento ante errores**

Una comprobación fallida no implicará automáticamente que el certificado esté caducado o no sea válido.

Se aplicarán los siguientes criterios:

1. Cada intento de comprobación generará un registro en `CertificateCheck`, independientemente de que termine correctamente o con un error.  
2. El resultado del intento se almacenará en `CertificateCheck.status`.  
3. Cuando se obtengan datos del certificado, se conservarán en el registro histórico correspondiente.  
4. Cuando no se puedan obtener datos del certificado, los campos opcionales relacionados con él permanecerán vacíos.  
5. Un error de conexión no modificará automáticamente el estado del certificado almacenado.  
6. Un error de comprobación no sobrescribirá los datos del último certificado conocido.  
7. Una comprobación satisfactoria actualizará la información del certificado actual y conservará el estado conocido más reciente.  
8. El historial permitirá distinguir entre el último intento realizado y la última información válida obtenida del certificado.

Los estados y resultados se implementarán mediante opciones controladas (`choices`) de Django para mantener valores consistentes.

## **10\. Reglas de caducidad y notificaciones**

Se utilizarán los siguientes umbrales:

| Días restantes | Clasificación | Notificación |
| :---- | :---- | :---- |
| Más de 30 | Válido | Ninguna. |
| 30 días | Próximo a caducar | Aviso de 30 días. |
| 15 días | Próximo a caducar | Aviso de 15 días. |
| 7 días | Próximo a caducar | Aviso de 7 días. |
| 0 o menos | Caducado | Aviso de caducidad. |

El sistema comprobará qué notificaciones se han enviado para evitar duplicados.

La fecha de caducidad se almacenará como fecha y hora. Los días restantes se calcularán utilizando la hora actual, evitando depender de cálculos realizados únicamente en la interfaz.

## **11\. Seguridad y prevención de SSRF**

La funcionalidad de comprobación TLS incorporará controles para impedir que los usuarios utilicen CertiWatch para conectarse a redes privadas o servicios internos.

Se aplicarán las siguientes medidas:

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

Se mantiene la siguiente distribución de responsabilidades:

| Integrante | Responsabilidad principal |
| :---- | :---- |
| Bryan | Gestión de dominios, certificados, comprobaciones TLS e historial. |
| Xiomara | Usuarios, autenticación, frontend, dashboard y pruebas JavaScript. |
| Fred | Notificaciones, correos electrónicos y comprobaciones automáticas. |

Las responsabilidades de implementación se distribuirán entre los integrantes, manteniendo una dirección técnica común.

La dirección técnica establecerá:

* Los criterios de arquitectura.  
* Los modelos, campos y relaciones.  
* Los contratos entre aplicaciones.  
* Las reglas de integración.  
* Los criterios de seguridad.  
* Las convenciones de desarrollo.  
* La estrategia de pruebas.  
* Las modificaciones necesarias cuando se detecten problemas técnicos.

Los integrantes serán responsables de implementar, comprender, probar e integrar las funcionalidades asignadas.

Todos participarán en:

* Configuración inicial.  
* Implementación de sus módulos.  
* Pruebas correspondientes.  
* Revisión del código.  
* Integración de funcionalidades.  
* Documentación.  
* Despliegue.

## **13\. Estrategia de pruebas**

Se utilizarán tres niveles de pruebas.

### **13.1. Backend**

Se utilizarán Pytest y pytest-django.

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

Se utilizará Vitest.

Se probarán:

* Funciones auxiliares.  
* Validaciones de formularios.  
* Formato de fechas.  
* Filtros.  
* Cálculos y elementos de interfaz implementados en JavaScript.

### **13.3. End-to-End**

Se utilizará Playwright.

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

También se configurará el mecanismo encargado de ejecutar las comprobaciones periódicas.

## **15\. Documentación técnica**

Se mantendrán los siguientes documentos dentro de `docs/`:

| Documento | Contenido |
| :---- | :---- |
| `requirements.md` | Requisitos funcionales y no funcionales. |
| `architecture.md` | Arquitectura y tecnologías. |
| `database.md` | Modelos, campos y relaciones. |
| `testing.md` | Estrategia y ejecución de pruebas. |
| `deployment.md` | Configuración y despliegue. |
| `ai-development.md` | Herramientas IA, prompts y decisiones de desarrollo. |

El `README.md` incluirá una descripción del proyecto, tecnologías utilizadas e instrucciones de instalación y ejecución local.

La documentación se mantendrá actualizada conforme evolucione el proyecto.

## **16\. Aplicación y mantenimiento de las decisiones técnicas**

Este documento constituye la referencia técnica para desarrollar CertiWatch.

Las decisiones recogidas en sus apartados establecen cómo debe construirse la aplicación y deberán respetarse durante la implementación.

Para mantener un seguimiento correcto del desarrollo se distinguirán los siguientes estados:

* **Decisión establecida:** criterio técnico definido que se utilizará como referencia.  
* **Recomendación:** alternativa técnica que todavía no se ha incorporado como decisión.  
* **Pendiente de implementación:** diseño o configuración ya definidos que todavía no están reflejados en el código.  
* **Pendiente de comprobación:** funcionalidad implementada que todavía debe probarse.  
* **Cambio necesario:** modificación justificada por un problema detectado o por un requisito que no se está cumpliendo.

La existencia de una decisión técnica documentada no significa que su implementación ya esté terminada.

Las cuestiones técnicas que todavía no estén definidas se analizarán y resolverán antes de iniciar la implementación correspondiente.

Cuando se detecte una incompatibilidad, un problema de seguridad o una contradicción con los requisitos, se determinará la modificación necesaria y se actualizará la documentación.

Los cambios que afecten a modelos, campos, relaciones, contratos entre aplicaciones o arquitectura deberán quedar documentados antes de su implementación.

La documentación, el código y las instrucciones de desarrollo deberán mantenerse coherentes entre sí.

## **17\. Resumen de decisiones técnicas**

| Área | Decisión establecida |
| :---- | :---- |
| Arquitectura | Monolítica con Django. |
| Frontend | Django Templates \+ Bootstrap. |
| Base de datos | PostgreSQL. |
| Usuario | Modelo personalizado basado en AbstractUser. |
| Dominio | Modelo Domain. |
| Certificado actual | Modelo Certificate, con relación uno a uno con Domain. |
| Historial | Modelo CertificateCheck, relacionado directamente con Domain. |
| Notificaciones | Modelo Notification. |
| Configuración de avisos | Modelo NotificationConfig. |
| Estados del certificado | valid, expiring, expired, invalid, unknown. |
| Resultados de comprobación | success, connection\_error, validation\_error, check\_error. |
| Actualización del certificado | Una comprobación satisfactoria actualiza el certificado actual; un fallo no sobrescribe la última información conocida. |
| Historial de comprobaciones | Cada intento genera un registro independiente. |
| Puerto inicial | 443\. |
| Asistente IA | GitHub Copilot. |
| Editor | Visual Studio Code y PyCharm (Bryan). |
| Repositorio | GitHub. |
| Estrategia de ramas | main \+ develop \+ feature \+ fix \+ docs. |
| Integración | Pull Requests. |
| Testing | Pytest \+ Vitest \+ Playwright. |
| Despliegue | Render. |
| Seguridad | Validación de hostname, DNS e IP y prevención SSRF. |
| Notificaciones | Avisos automáticos por correo electrónico. |

---

**Fin del documento.**

&nbsp;