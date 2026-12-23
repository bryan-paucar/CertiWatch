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

Este documento constituye la referencia técnica principal para la implementación de CertiWatch y desarrolla técnicamente los criterios de dirección establecidos en el documento de criterios de dirección técnica y gestión del desarrollo.

Todas las funcionalidades deberán desarrollarse siguiendo las decisiones aquí establecidas.

Las cuestiones técnicas serán analizadas y resueltas por ChatGPT, que asumirá la dirección técnica del proyecto. No se trasladará al equipo la responsabilidad de investigar, comparar o elegir soluciones de programación que correspondan a esa dirección técnica.

Cualquier modificación técnica deberá estar justificada, ser coherente con los requisitos del proyecto y reflejarse en la documentación correspondiente antes de su implementación cuando afecte a la arquitectura, los modelos, las relaciones, la seguridad o los contratos entre módulos.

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
| Editor de código | Visual Studio Code y PyCharm |
| Asistente de programación | GitHub Copilot |
| Dirección técnica y análisis | ChatGPT |
| Despliegue | Render |

La aplicación utilizará una arquitectura monolítica basada en Django. El backend y la generación de páginas HTML estarán integrados en el mismo proyecto.

No se utilizará React ni se desarrollará una API REST independiente en la primera versión.

La incorporación de nuevas tecnologías solo se realizará cuando exista una necesidad técnica justificada y se haya documentado la decisión correspondiente.

## **3\. Herramientas de desarrollo y Vibe Coding**

El desarrollo utilizará ChatGPT y GitHub Copilot con funciones diferenciadas.

### **3.1. ChatGPT: dirección técnica**

ChatGPT será responsable de dirigir técnicamente el desarrollo.

Sus responsabilidades incluyen:

* Analizar los requisitos y la documentación existente.  
* Investigar las alternativas técnicas cuando sea necesario.  
* Diseñar y revisar la arquitectura.  
* Definir los modelos, campos, relaciones y reglas de negocio.  
* Establecer los contratos entre aplicaciones.  
* Seleccionar las soluciones de implementación.  
* Definir los criterios de seguridad.  
* Diseñar la estrategia de pruebas.  
* Analizar errores y determinar sus soluciones.  
* Revisar la coherencia entre el código y la documentación.  
* Determinar las modificaciones necesarias.  
* Preparar las instrucciones de implementación.  
* Mantener actualizadas las decisiones técnicas.

ChatGPT tomará directamente las decisiones técnicas que estén dentro del alcance y los requisitos establecidos para CertiWatch.

No solicitará al equipo que elija entre alternativas técnicas cuando pueda realizar el análisis y determinar la solución adecuada.

Si existe una limitación real que impide tomar una decisión —por ejemplo, falta de acceso a un entorno, información no disponible o una contradicción con un requisito funcional— identificará exactamente qué información o actuación resulta imprescindible.

### **3.2. GitHub Copilot: asistencia de programación**

GitHub Copilot se utilizará como herramienta de programación para ejecutar las tareas definidas por la dirección técnica.

Podrá utilizarse para:

* Generar código y estructuras iniciales.  
* Implementar funcionalidades.  
* Crear pruebas automatizadas.  
* Detectar y resolver errores.  
* Refactorizar código.  
* Analizar código existente.  
* Elaborar documentación técnica.  
* Aplicar cambios en los archivos del proyecto.

Copilot deberá respetar las instrucciones, decisiones técnicas y límites de alcance establecidos.

No sustituirá la dirección técnica de ChatGPT ni decidirá unilateralmente cambios de arquitectura, modelos, relaciones, contratos entre aplicaciones o criterios de seguridad.

Cuando detecte un posible problema o una alternativa técnica, deberá comunicarlo para que se analice y se determine la solución correspondiente.

### **3.3. Procedimiento de desarrollo**

El desarrollo se organizará mediante tareas concretas y progresivas.

ChatGPT determinará qué debe realizarse, por qué, en qué archivos, con qué criterios y cómo comprobar el resultado.

Las instrucciones dirigidas a Copilot deberán ser suficientemente específicas para evitar modificaciones fuera del alcance previsto.

Se utilizarán prompts específicos y se documentarán los prompts y las decisiones de desarrollo relevantes en `docs/ai-development.md`.

El código generado deberá revisarse y probarse antes de integrarse.

La revisión técnica de la solución corresponderá a ChatGPT. El equipo colaborará en la implementación y facilitará los resultados de las pruebas que requieran ejecución en sus entornos.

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
3. Realizar exclusivamente los cambios definidos para esa tarea.  
4. Guardar los cambios mediante commits.  
5. Subir la rama a GitHub.  
6. Crear un Pull Request hacia `develop`.  
7. Realizar la revisión técnica correspondiente.  
8. Ejecutar las pruebas necesarias.  
9. Integrar los cambios cuando se cumplan los criterios establecidos.

No se realizarán desarrollos directamente sobre `main` ni `develop`.

Las ramas permanentes estarán protegidas para evitar modificaciones directas y mantener un historial de integración controlado.

ChatGPT determinará el procedimiento de integración y los criterios técnicos que deben cumplirse. Copilot podrá ayudar a preparar los cambios, pero no decidirá por su cuenta cuándo una modificación de arquitectura o funcionalidad debe integrarse.

### **4.4. Convenciones de commits**

Se utilizará **Conventional Commits**.

Formato:

```
tipo(ámbito): descripción del cambio
```

Los tipos se escribirán en inglés y las descripciones en español.

Tipos principales:

* `feat`: nuevas funcionalidades.  
* `fix`: correcciones de errores.  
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

La estructura podrá evolucionar cuando existan necesidades justificadas. Cualquier cambio que afecte a la organización general deberá quedar documentado.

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

Los modelos, campos y relaciones definidos en este documento constituyen el diseño técnico de referencia.

ChatGPT será responsable de revisar su coherencia y determinar las modificaciones que sean necesarias antes de implementarlas.

### **7.1. User**

Representa a los usuarios registrados.

Se utilizará el modelo personalizado basado en `AbstractUser`.

La autenticación y gestión de usuarios se realizará mediante los mecanismos integrados de Django.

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
3. El resultado del intento se almacenará en `status`.  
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
| Caducado | `expired` | Certificado cuya fecha de caducidad ya ha pasado y cuya caducidad se ha podido determinar de forma fiable. |
| No válido | `invalid` | Certificado que no supera la validación TLS por un motivo distinto de la caducidad. |
| Desconocido | `unknown` | Existe información insuficiente para determinar el estado del certificado. |

Criterios de clasificación:

* `valid`: el certificado ha superado la validación correspondiente y quedan más de 30 días hasta su caducidad.  
* `expiring`: el certificado ha superado la validación correspondiente y quedan 30 días o menos hasta su caducidad, siempre que todavía no haya caducado.  
* `expired`: la fecha y hora de caducidad del certificado ya han pasado y se dispone de información suficiente para atribuir esa caducidad al certificado correspondiente.  
* `invalid`: el certificado presenta un problema de validación TLS distinto de la caducidad.  
* `unknown`: no existe información suficiente para determinar el estado.

Los estados se almacenarán en el campo `Certificate.status`.

En el historial de comprobaciones se conservará el estado detectado en cada intento mediante `CertificateCheck.certificate_status`, cuando exista información suficiente para determinarlo.

**Criterio especial para certificados caducados durante el handshake TLS:**

La conexión TLS se realizará siempre con la verificación de certificados habilitada.

Cuando el handshake falle porque Python detecte un error de caducidad, puede que el error corresponda al certificado final del servidor o a un certificado intermedio de la cadena de confianza.

Si la información disponible no permite identificar de forma fiable qué certificado de la cadena ha caducado, no se asignará automáticamente el estado `expired` al certificado del dominio.

En ese caso, el intento se registrará como `check_error`, con `certificate_status=None`, y no se modificará el certificado actual almacenado.

No se deshabilitará la verificación TLS para obtener información de un certificado que haya provocado un fallo de validación.

### **9.2. Resultados de las comprobaciones**

| Resultado | Valor interno | Significado |
| :---- | :---- | :---- |
| Correcta | `success` | Comprobación realizada correctamente. |
| Error de conexión | `connection_error` | No se pudo resolver el dominio o establecer la conexión TCP. |
| Error de validación | `validation_error` | Falló la validación TLS por un motivo de confianza o identidad distinto de la caducidad. |
| Error de comprobación | `check_error` | Se produjo un error interno, inesperado o una situación que no permite determinar con seguridad el estado del certificado. |

El resultado de cada intento se almacenará en el campo `CertificateCheck.status`.

Los valores anteriores se mantendrán como opciones controladas (`choices`) de Django. No se añadirán nuevos estados sin una decisión técnica documentada.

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

#### **Clasificación de errores del servicio TLS**

El servicio centralizado utilizará los siguientes criterios:

| Situación | `CertificateCheck.status` | `certificate_status` |
| :---- | :---- | :---- |
| Error de resolución DNS o de conexión TCP | `connection_error` | `None` |
| Error de validación TLS distinto de caducidad, como hostname incorrecto o cadena no confiable | `validation_error` | `invalid` |
| Error de caducidad durante el handshake cuando no pueda identificarse con fiabilidad el certificado afectado | `check_error` | `None` |
| Error interno, inesperado o fallo al procesar datos del certificado | `check_error` | `None` |
| Comprobación TLS satisfactoria | `success` | Estado calculado del certificado |

Los errores deberán almacenarse mediante mensajes descriptivos y controlados, sin exponer información sensible del entorno, credenciales ni datos internos innecesarios.

#### **Persistencia de los resultados**

La operación de red se realizará fuera de las transacciones de escritura de la base de datos.

Una vez finalizada la comprobación, el servicio persistirá el resultado y su historial mediante una transacción de base de datos.

Cada intento admitido por el servicio generará un registro histórico, también cuando se produzca un error.

Si la comprobación es satisfactoria y los datos del certificado están completos y pueden representarse conforme a los campos del modelo, se creará o actualizará el registro `Certificate`.

Si la comprobación falla, no se modificará el registro `Certificate` existente.

Si la persistencia en la base de datos falla, el error se propagará. No se considerará que el historial ha quedado guardado cuando la operación de escritura no haya terminado correctamente.

#### **Protección frente a comprobaciones concurrentes**

El servicio deberá impedir que una comprobación iniciada anteriormente sobrescriba el resultado de otra comprobación más reciente.

Para ello:

* Se registrará el instante de inicio de cada comprobación.  
* Las operaciones de red no mantendrán bloqueada una transacción de base de datos.  
* La persistencia se realizará dentro de una transacción atómica.  
* Se bloqueará la fila del dominio durante la actualización de los registros.  
* Antes de actualizar `Certificate`, se comprobará que el resultado no sea anterior a la información satisfactoria ya almacenada.

El historial conservará todos los intentos, aunque una comprobación antigua no pueda actualizar el certificado actual por existir un resultado posterior.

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

Las preferencias de cada usuario se gestionarán mediante `NotificationConfig`.

La generación y el envío de avisos deberán respetar:

* La activación o desactivación de las notificaciones.  
* El correo electrónico configurado para el destinatario.  
* Los umbrales seleccionados.  
* El estado del certificado.  
* La huella digital del certificado.  
* La prevención de notificaciones duplicadas.

Los avisos de caducidad solo se generarán cuando el estado `expired` se haya podido determinar de forma fiable. Un error de conexión o un fallo de validación TLS no se interpretará automáticamente como caducidad.

## **11\. Seguridad y prevención de SSRF**

La funcionalidad de comprobación TLS incorporará controles para impedir que los usuarios utilicen CertiWatch para conectarse a redes privadas o servicios internos.

La protección se implementará en el servicio de comprobación, no únicamente en los formularios o en la interfaz.

### **11.1. Validación del dominio y del puerto**

Antes de realizar cualquier operación DNS o conexión de red:

1. Se comprobará que el objeto `Domain` existe y corresponde a un registro persistido.  
2. Se validará expresamente el hostname, sin confiar exclusivamente en que el modelo lo haya validado.  
3. Se normalizará el hostname para su uso en la comprobación.  
4. Se comprobará que el puerto sea exactamente 443\.  
5. Si el puerto no es 443, se rechazará la comprobación antes de realizar consultas DNS o conexiones.

El modelo `Domain` podrá almacenar puertos entre 1 y 65535, pero el servicio TLS inicial solo permitirá el puerto 443\.

### **11.2. Resolución DNS y validación de direcciones IP**

El servicio resolverá el hostname mediante las funciones estándar de Python, admitiendo direcciones IPv4 e IPv6.

Se aplicarán las siguientes reglas:

1. Se obtendrán las direcciones asociadas al hostname mediante `socket.getaddrinfo()`.  
2. Se analizarán todas las direcciones devueltas, no solamente la primera.  
3. Se bloquearán las direcciones privadas, loopback, link-local, multicast, reservadas, no especificadas y cualquier otra dirección que no sea globalmente enrutable.  
4. Se comprobarán también las direcciones IPv4 representadas como direcciones IPv4 mapeadas en IPv6.  
5. Se rechazarán las direcciones que no puedan analizarse o validarse correctamente.  
6. Si una respuesta DNS contiene al menos una dirección prohibida, se rechazará la comprobación completa.  
7. Se eliminarán las direcciones duplicadas antes de iniciar las conexiones.  
8. No se permitirá que una dirección obtenida posteriormente sustituya a una dirección previamente validada sin repetir el proceso completo de validación.

La política será conservadora: no se intentará conectar a una dirección pública de una respuesta DNS cuando otra dirección de la misma respuesta haya resultado prohibida.

### **11.3. Prevención de DNS rebinding**

Una vez obtenidas y validadas las direcciones IP:

* El servicio conectará directamente a una de las direcciones numéricas previamente validadas.  
* No volverá a resolver el hostname para establecer la conexión.  
* No utilizará una función de conexión que pueda resolver de nuevo el hostname de forma implícita.  
* Se conservará el hostname original para la identificación TLS.

Esta separación entre resolución, validación y conexión evita que un cambio de respuesta DNS entre la validación y la conexión permita alcanzar una dirección no autorizada.

### **11.4. Conexión TLS y validación del certificado**

Las conexiones utilizarán exclusivamente las bibliotecas estándar de Python:

* `socket`  
* `ssl`

Se utilizará `ssl.create_default_context()` para crear un contexto TLS con la verificación de certificados habilitada.

La validación de certificados no se deshabilitará bajo ninguna circunstancia.

Se aplicarán los siguientes criterios:

1. La conexión TCP se establecerá directamente contra la IP validada.  
2. El puerto utilizado será 443\.  
3. El handshake TLS se realizará con el contexto de verificación predeterminado.  
4. Se utilizará el hostname original mediante `server_hostname` para enviar SNI.  
5. La validación de identidad del certificado se realizará contra el hostname original.  
6. No se utilizará `CERT_NONE`.  
7. No se desactivará la comprobación del hostname.  
8. No se utilizará una conexión TLS sin verificación para recuperar certificados rechazados.

La IP se utilizará exclusivamente como destino de conexión. El hostname continuará siendo la identidad del servidor durante la negociación TLS.

### **11.5. Tratamiento de múltiples direcciones DNS**

Cuando el hostname tenga varias direcciones IP válidas y globalmente enrutable:

1. Se probarán las direcciones validadas en el orden obtenido, sin duplicados.  
2. Si se produce un error de conexión TCP, se podrá continuar con la siguiente dirección.  
3. Si una dirección permite establecer una conexión TLS correctamente, se utilizará el resultado obtenido.  
4. Si se produce un error de validación TLS, se detendrá la comprobación y no se intentará ocultar ese error probando otra dirección.  
5. Si todas las direcciones terminan con errores de conexión, se registrará `connection_error`.  
6. Se generará un único resultado histórico por cada invocación del servicio, no un registro independiente por cada dirección IP intentada.

Una respuesta DNS que contenga una dirección prohibida provocará el rechazo completo antes de iniciar cualquier conexión.

### **11.6. Timeouts y limitación de recursos**

Se establecerán tiempos máximos para:

* La conexión TCP.  
* La negociación TLS (handshake).

Los límites se aplicarán de forma explícita para evitar conexiones indefinidas.

La resolución DNS mediante `socket.getaddrinfo()` puede bloquear durante un tiempo que no queda limitado por el timeout aplicado posteriormente al socket TCP.

Por tanto:

* No se afirmará que el timeout de conexión limita también la resolución DNS.  
* Se documentará esta limitación del resolver del sistema.  
* Se mantendrán medidas de control de salida de red en el entorno de ejecución cuando estén disponibles.  
* Se evitará realizar operaciones de red innecesarias.  
* Se aplicarán mecanismos de limitación de frecuencia de comprobaciones para reducir el consumo de recursos y el abuso del servicio.

### **11.7. Extracción y tratamiento de datos del certificado**

Los datos del certificado solo se procesarán después de un handshake TLS satisfactorio.

Se obtendrán:

* Nombre común (`common_name`).  
* Emisor (`issuer`).  
* Fecha de inicio de validez (`valid_from`).  
* Fecha de caducidad (`valid_until`).  
* Huella digital SHA-256 (`fingerprint`).

La huella digital se calculará sobre la representación DER del certificado mediante `hashlib.sha256()` y se almacenará en formato hexadecimal.

Las fechas se convertirán a valores conscientes de zona horaria y se normalizarán a UTC.

No se inventarán atributos que no estén presentes en el certificado.

Si falta un dato obligatorio para representar el certificado actual, o un valor supera la capacidad del campo correspondiente del modelo:

* No se truncará silenciosamente.  
* No se inventará un valor alternativo.  
* Se registrará el intento como `check_error`.  
* No se actualizará el certificado actual.  
* Se conservará el error de forma controlada en el historial.

### **11.8. Servicio único de comprobación**

Las comprobaciones manuales y automáticas utilizarán el mismo servicio centralizado de conexión segura.

El servicio será responsable de:

* Validar el dominio y el puerto.  
* Resolver y validar las direcciones IP.  
* Prevenir DNS rebinding.  
* Establecer conexiones directas a IP previamente validadas.  
* Realizar el handshake TLS con verificación obligatoria.  
* Extraer los datos del certificado.  
* Clasificar su estado.  
* Registrar el resultado histórico.  
* Actualizar el certificado actual únicamente cuando corresponda.

No se duplicará la lógica de conexión TLS en vistas, formularios, tareas automáticas u otros módulos.

Se tomará como referencia la guía de prevención SSRF de OWASP.

Los controles de seguridad no deberán depender únicamente de la validación de formularios o de la interfaz. Se aplicarán también en el servicio que realice la conexión.

## **12\. Responsabilidades de desarrollo**

Se mantiene la siguiente distribución de responsabilidades de implementación:

| Integrante | Responsabilidad principal |
| :---- | :---- |
| Bryan | Gestión de dominios, certificados, comprobaciones TLS e historial. |
| Xiomara | Usuarios, autenticación, frontend, dashboard y pruebas JavaScript. |
| Fred | Notificaciones, correos electrónicos y comprobaciones automáticas. |

Esta distribución organiza el trabajo de implementación. No supone que cada integrante deba tomar decisiones técnicas independientes sobre su módulo.

La dirección técnica de ChatGPT será común a todas las aplicaciones y funcionalidades.

ChatGPT establecerá:

* Los criterios de arquitectura.  
* Los modelos, campos y relaciones.  
* Los contratos entre aplicaciones.  
* Las reglas de integración.  
* Los criterios de seguridad.  
* Las convenciones de desarrollo.  
* La estrategia de pruebas.  
* Las modificaciones necesarias cuando se detecten problemas técnicos.  
* Las instrucciones para implementar las funcionalidades.  
* Los criterios para considerar terminada una tarea.

GitHub Copilot ejecutará las tareas de programación siguiendo las instrucciones y decisiones técnicas establecidas.

Los integrantes serán responsables de las actuaciones que requieran su participación, como ejecutar instrucciones en sus equipos, utilizar sus cuentas y permisos, facilitar resultados de comandos y pruebas, y colaborar en la integración y despliegue.

La distribución de trabajo no limita la capacidad de ChatGPT para analizar, revisar o dirigir técnicamente cualquier módulo del proyecto.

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

Las pruebas del servicio TLS deberán utilizar mocks y mecanismos controlados para no depender de conexiones reales a Internet ni de certificados externos inestables.

Se comprobarán, como mínimo, los siguientes escenarios:

* Rechazo de dominios o hostnames inválidos.  
* Rechazo de puertos distintos de 443 antes de realizar operaciones DNS.  
* Resolución DNS de direcciones IPv4 e IPv6.  
* Rechazo de direcciones privadas, loopback, link-local, multicast, reservadas y no especificadas.  
* Tratamiento de direcciones IPv4 mapeadas en IPv6.  
* Rechazo de respuestas DNS que contengan direcciones prohibidas.  
* Eliminación de direcciones duplicadas.  
* Conexión directa a las IP previamente validadas.  
* Conservación del hostname original para SNI y validación TLS.  
* Verificación TLS obligatoria.  
* Aplicación de timeouts de conexión y handshake.  
* Continuación ante errores de conexión y detención ante errores de validación TLS.  
* Clasificación correcta de los errores.  
* Tratamiento conservador de errores de caducidad durante el handshake.  
* Extracción de los datos del certificado.  
* Cálculo de la huella SHA-256.  
* Normalización de fechas a UTC.  
* Clasificación de certificados válidos, próximos a caducar y caducados.  
* Registro histórico de todos los intentos.  
* Actualización del certificado actual únicamente tras una comprobación satisfactoria.  
* Conservación del certificado actual ante comprobaciones fallidas.  
* Protección frente a resultados concurrentes que puedan sobrescribir información más reciente.

No se utilizarán certificados reales ni conexiones externas como requisito para superar las pruebas automatizadas.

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

### **13.4. Responsabilidad sobre las pruebas**

ChatGPT definirá los casos de prueba, analizará los resultados disponibles y determinará las correcciones necesarias.

Copilot podrá crear y ejecutar las pruebas cuando el entorno lo permita.

Cuando una prueba requiera acceso a un equipo local, servicio externo, cuenta o permiso que ChatGPT no tenga disponible, se facilitarán instrucciones concretas para obtener el resultado.

No se considerará verificada una funcionalidad únicamente porque se haya generado su código.

Se distinguirá entre:

* Código implementado.  
* Pruebas ejecutadas.  
* Pruebas superadas.  
* Funcionalidad verificada.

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

ChatGPT definirá los procedimientos técnicos de configuración y despliegue. Las actuaciones que necesiten acceso a cuentas o servicios externos se realizarán mediante las instrucciones correspondientes.

Los secretos y credenciales reales nunca deberán incorporarse al repositorio ni compartirse en conversaciones o documentación pública.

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

ChatGPT será responsable de determinar qué documentación debe actualizarse cuando se tome una decisión técnica o se modifique una implementación.

Los documentos deberán mantener coherencia entre sí. Si se detectan contradicciones, ChatGPT determinará cuál es la decisión vigente y qué archivos deben corregirse.

## **16\. Aplicación y mantenimiento de las decisiones técnicas**

Este documento constituye la referencia técnica para desarrollar CertiWatch.

Las decisiones recogidas en sus apartados establecen cómo debe construirse la aplicación y deberán respetarse durante la implementación.

### **16.1. Autoridad para tomar decisiones técnicas**

ChatGPT asumirá la dirección técnica del proyecto y resolverá las cuestiones de programación, arquitectura, diseño de datos, seguridad, integración y pruebas.

Para ello:

1. Revisará primero las decisiones y documentación existentes.  
2. Analizará las necesidades de la funcionalidad.  
3. Investigará las alternativas cuando sea necesario.  
4. Determinará la solución técnicamente más adecuada.  
5. Documentará la decisión cuando corresponda.  
6. Preparará las instrucciones de implementación.

No será necesario solicitar aprobación al equipo para adoptar decisiones técnicas que se encuentren dentro de los requisitos y objetivos establecidos.

Solo se solicitará intervención humana cuando exista una cuestión que no pueda resolverse técnicamente sin disponer de información, acceso, permiso o una decisión funcional u organizativa que corresponda al equipo.

### **16.2. Estados de las decisiones y tareas**

Para mantener un seguimiento correcto del desarrollo se distinguirán los siguientes estados:

* **Decisión establecida:** criterio técnico definido por ChatGPT que se utilizará como referencia.  
* **Análisis técnico en curso:** cuestión que necesita investigación adicional antes de determinar la solución.  
* **Pendiente de implementación:** diseño o configuración ya definidos que todavía no están reflejados en el código.  
* **Pendiente de comprobación:** funcionalidad implementada que todavía debe probarse o cuya verificación no se ha completado.  
* **Cambio necesario:** modificación justificada por un problema detectado o por un requisito que no se está cumpliendo.

Una alternativa técnica en análisis no constituye una decisión definitiva.

Una vez completado el análisis, ChatGPT establecerá la solución y actualizará la documentación correspondiente.

No se utilizará el estado de recomendación como mecanismo para dejar decisiones técnicas esperando una aprobación innecesaria del equipo.

### **16.3. Modificación de decisiones existentes**

Cuando se detecte una incompatibilidad, un problema de seguridad, una limitación técnica o una contradicción con los requisitos, ChatGPT determinará la modificación necesaria.

Antes de implementar cambios que afecten a elementos importantes se deberá:

1. Identificar el problema.  
2. Analizar sus consecuencias.  
3. Determinar la solución adecuada.  
4. Actualizar la documentación correspondiente.  
5. Preparar las instrucciones de implementación.

Los cambios que afecten a modelos, campos, relaciones, contratos entre aplicaciones o arquitectura deberán quedar documentados antes de su implementación.

No se realizarán cambios por preferencia personal ni se introducirán tecnologías innecesarias.

### **16.4. Coherencia entre documentación y código**

La documentación, el código y las instrucciones de desarrollo deberán mantenerse coherentes entre sí.

La existencia de una decisión técnica documentada no significa que su implementación ya esté terminada.

Del mismo modo, una funcionalidad implementada no se considerará completamente verificada hasta que se hayan ejecutado las comprobaciones correspondientes.

ChatGPT mantendrá esta distinción y determinará los pasos necesarios para completar cada tarea.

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
| Estados del certificado | `valid`, `expiring`, `expired`, `invalid`, `unknown`. |
| Resultados de comprobación | `success`, `connection_error`, `validation_error`, `check_error`. |
| Actualización del certificado | Una comprobación satisfactoria actualiza el certificado actual; un fallo no sobrescribe la última información conocida. |
| Historial de comprobaciones | Cada intento genera un registro independiente. |
| Puerto inicial | 443\. |
| Servicio TLS | Servicio centralizado para comprobaciones manuales y automáticas. |
| Validación TLS | Verificación de cadena e identidad siempre habilitada. |
| SNI | Se utiliza el hostname original, incluso cuando la conexión se realiza directamente a una IP. |
| Seguridad SSRF | Validación del hostname, DNS e IP, bloqueo de direcciones no globales y prevención de DNS rebinding. |
| Direcciones DNS | Se validan todas las direcciones; si alguna está prohibida, se rechaza la comprobación completa. |
| Conexión | Se conecta directamente a una IP previamente validada. |
| Errores de conexión | Se registran como `connection_error`; no implican que el certificado esté caducado. |
| Caducidad durante handshake | Si no se puede identificar con fiabilidad el certificado caducado, se registra `check_error` y no se atribuye `expired`. |
| Concurrencia | Una comprobación antigua no puede sobrescribir información satisfactoria más reciente. |
| Timeouts | Límites explícitos para conexión y handshake; se documenta la limitación del resolver DNS del sistema. |
| Extracción de certificado | Datos obtenidos únicamente tras un handshake satisfactorio. |
| Huella digital | SHA-256 del certificado DER, en hexadecimal. |
| Fechas | Valores conscientes de zona horaria y normalizados a UTC. |
| Notificaciones | Avisos automáticos por correo electrónico. |
| Umbrales de notificación | 30, 15, 7 y 0 días. |
| Dirección técnica | ChatGPT. |
| Asistente de programación | GitHub Copilot. |
| Editor | Visual Studio Code y PyCharm. |
| Repositorio | GitHub. |
| Estrategia de ramas | `main` \+ `develop` \+ `feature` \+ `fix` \+ `docs`. |
| Integración | Pull Requests. |
| Testing | Pytest \+ pytest-django \+ Vitest \+ Playwright. |
| Despliegue | Render. |

---

**Fin del documento.**

&nbsp;