# **CertiWatch — Documento de definición del proyecto**

**Proyecto:** Vibe Coding para Administración de Sistemas  
**Nombre de la aplicación:** CertiWatch  
**Tipo de aplicación:** Aplicación web de gestión y monitorización de certificados digitales y dominios.  
**Estado:** Proyecto seleccionado. Fase de análisis y diseño.  
**Fecha de entrega:** 12 de enero de 2027\.

---

# **1\. Descripción general**

## **1.1. ¿Qué es CertiWatch?**

CertiWatch es una aplicación web destinada a administradores de sistemas que permite gestionar dominios y supervisar el estado de sus certificados digitales SSL/TLS.

La aplicación centralizará el registro de dominios, la consulta de información de sus certificados, el seguimiento de sus fechas de caducidad y el historial de comprobaciones realizadas.

Además, incorporará un sistema de notificaciones automáticas por correo electrónico que avisará a los usuarios cuando un certificado esté próximo a caducar o haya caducado.

El objetivo principal es ayudar a prevenir interrupciones de servicios, problemas de seguridad y errores de disponibilidad provocados por certificados digitales caducados o incorrectamente configurados.

## **1.2. Problema que resuelve**

Los administradores de sistemas tienen que supervisar numerosos dominios, servicios web y certificados digitales.

La gestión manual de estos elementos puede provocar problemas como:

* No detectar que un certificado está próximo a caducar.  
* Olvidar renovar un certificado a tiempo.  
* No conocer el estado actual de los certificados de una organización.  
* No disponer de un historial de comprobaciones.  
* No recibir avisos cuando se produce un problema.  
* Tener la información repartida entre diferentes herramientas y documentos.

CertiWatch pretende solucionar estos problemas mediante una plataforma centralizada que facilite la supervisión y gestión de los certificados digitales.

# **2\. Objetivos del proyecto**

## **2.1. Objetivo general**

Diseñar, desarrollar y desplegar una aplicación web funcional que permita gestionar dominios, comprobar certificados SSL/TLS y automatizar las notificaciones relacionadas con sus fechas de caducidad.

## **2.2. Objetivos específicos**

1. Implementar un sistema de registro e inicio de sesión.  
2. Permitir a los usuarios registrar y gestionar dominios.  
3. Obtener información de certificados SSL/TLS mediante conexiones reales.  
4. Comprobar la validez y las fechas de caducidad de los certificados.  
5. Almacenar los resultados de las comprobaciones en PostgreSQL.  
6. Mantener un historial de las comprobaciones realizadas.  
7. Identificar certificados próximos a caducar, caducados o con problemas de validación.  
8. Implementar comprobaciones automáticas periódicas.  
9. Enviar notificaciones por correo electrónico ante situaciones relevantes.  
10. Proporcionar un dashboard que facilite la visualización del estado general de los dominios y certificados.

# **3\. Funcionalidades de la aplicación**

La aplicación se organizará en diferentes módulos funcionales.

## **3.1. Gestión de usuarios y autenticación**

Permitirá a los usuarios acceder de forma segura a la aplicación.

Funcionalidades:

* Registro de usuarios.  
* Inicio de sesión.  
* Cierre de sesión.  
* Protección de las páginas privadas.  
* Asociación de los dominios a sus propietarios.  
* Restricción del acceso a la información según los permisos correspondientes.

Se utilizará el sistema de autenticación proporcionado por Django.

## **3.2. Gestión de dominios**

Permitirá registrar y administrar los dominios que se desean supervisar.

Funcionalidades:

* Registrar nuevos dominios.  
* Consultar los dominios registrados.  
* Modificar su información.  
* Eliminar dominios.  
* Consultar el estado de su certificado.  
* Acceder al historial de comprobaciones.  
* Buscar y filtrar dominios.

Cada dominio estará asociado a un usuario o ámbito de gestión definido por la aplicación.

## **3.3. Gestión de certificados**

Permitirá consultar y almacenar información de los certificados digitales detectados durante las comprobaciones.

Información que se podrá obtener:

* Nombre común (Common Name).  
* Nombres alternativos (Subject Alternative Names), cuando estén disponibles.  
* Emisor del certificado.  
* Fecha de inicio de validez.  
* Fecha de caducidad.  
* Días restantes hasta la caducidad.  
* Información de la cadena de certificados, cuando corresponda.  
* Resultado de la validación TLS.

La aplicación no generará ni renovará certificados. Su función será supervisarlos y proporcionar información sobre su estado.

## **3.4. Comprobación de certificados TLS**

Será una de las funcionalidades principales de CertiWatch.

La aplicación realizará conexiones TLS con los dominios registrados para obtener información de sus certificados.

Se contemplarán dos modalidades:

**Comprobación manual:**

El usuario podrá solicitar una comprobación desde la interfaz de la aplicación.

**Comprobación automática:**

La aplicación realizará comprobaciones periódicas de los dominios registrados mediante un mecanismo de tareas programadas.

Los resultados se almacenarán en la base de datos para poder consultar su evolución.

Se contemplarán situaciones como:

* Certificado válido.  
* Certificado próximo a caducar.  
* Certificado caducado.  
* Error de conexión.  
* Certificado no válido.  
* Error durante la comprobación.

Los errores de conexión deberán distinguirse de los errores de validación del certificado.

## **3.5. Dashboard**

Será la pantalla principal de la aplicación.

Permitirá consultar de un vistazo la situación general de los certificados supervisados.

Información propuesta:

* Número total de dominios registrados.  
* Número de certificados válidos.  
* Certificados próximos a caducar.  
* Certificados caducados.  
* Comprobaciones con errores.  
* Próximos vencimientos.  
* Últimas comprobaciones realizadas.

El objetivo es facilitar la identificación rápida de problemas que requieran atención.

## **3.6. Historial de comprobaciones**

Cada comprobación realizada quedará registrada.

El historial permitirá consultar:

* Dominio comprobado.  
* Fecha y hora de la comprobación.  
* Fecha de caducidad detectada.  
* Resultado de la comprobación.  
* Información relevante del certificado.  
* Errores producidos, si los hubiera.

Esto permitirá comparar resultados y conocer la evolución del estado de cada certificado.

## **3.7. Sistema de notificaciones por correo electrónico**

Esta funcionalidad constituye el punto adicional obligatorio elegido para el proyecto.

CertiWatch enviará correos electrónicos automáticos cuando se detecten situaciones relevantes relacionadas con la caducidad de los certificados.

Se proponen los siguientes umbrales:

* 30 días antes de la caducidad.  
* 15 días antes de la caducidad.  
* 7 días antes de la caducidad.  
* Cuando el certificado haya caducado.

Características:

* Envío automático de correos.  
* Configuración de destinatarios.  
* Identificación del dominio afectado.  
* Inclusión de la fecha de caducidad.  
* Registro de las notificaciones enviadas.  
* Prevención del envío repetido de un mismo aviso.

El sistema deberá comprobar qué notificaciones se han enviado para evitar duplicados.

La integración se realizará mediante el sistema de correo electrónico de Django y un servicio SMTP.

# **4\. Alcance y limitaciones**

Para mantener el proyecto dentro de un alcance viable, se establecen las siguientes limitaciones.

## **4.1. Funcionalidades incluidas**

* Gestión de usuarios.  
* Gestión de dominios.  
* Consulta de certificados TLS.  
* Comprobaciones manuales.  
* Comprobaciones automáticas periódicas.  
* Almacenamiento de resultados.  
* Historial de comprobaciones.  
* Dashboard.  
* Notificaciones automáticas por correo electrónico.

## **4.2. Funcionalidades excluidas**

En la primera versión, CertiWatch no realizará las siguientes operaciones:

* Generar certificados digitales.  
* Renovar certificados automáticamente.  
* Instalar certificados en servidores.  
* Gestionar autoridades certificadoras.  
* Ejecutar comandos remotos mediante SSH.  
* Administrar directamente servidores web.  
* Monitorizar la disponibilidad general de los servicios.  
* Ejecutar auditorías completas de seguridad de los servidores.

La aplicación se centrará exclusivamente en la gestión y supervisión de dominios y certificados TLS.

# **5\. Usuarios y permisos**

La aplicación estará orientada a varios usuarios.

Cada usuario podrá gestionar sus propios dominios y consultar los certificados asociados.

Se deberá garantizar que un usuario no pueda acceder ni modificar los dominios de otros usuarios sin autorización.

Se utilizará el sistema de autenticación y autorización de Django.

La definición definitiva de los roles y permisos se realizará durante el diseño funcional.

# **6\. Arquitectura y tecnologías**

Se utilizará una arquitectura monolítica basada en Django.

Esto significa que el backend y la generación de las páginas HTML estarán integrados en un mismo proyecto.

No se desarrollará un frontend independiente mediante React ni una API REST separada, ya que no son necesarios para los objetivos iniciales.

## **6.1. Stack tecnológico**

| Componente | Tecnología |
| :---- | :---- |
| Lenguaje principal | Python |
| Framework web | Django |
| Frontend | HTML, CSS, Bootstrap y JavaScript |
| Base de datos | PostgreSQL |
| ORM | Django ORM |
| Comprobaciones TLS | Bibliotecas estándar de Python (`ssl` y `socket`) |
| Correo electrónico | Django Email \+ SMTP |
| Tests backend | Pytest \+ pytest-django |
| Tests frontend | Vitest |
| Tests E2E | Playwright |
| Despliegue | Render |
| Control de versiones | Git \+ GitHub |

## **6.2. Justificación tecnológica**

Se ha elegido Python porque los integrantes del equipo tienen conocimientos previos de este lenguaje.

Django proporciona funcionalidades integradas que permiten acelerar el desarrollo:

* Autenticación.  
* Gestión de sesiones.  
* ORM.  
* Migraciones.  
* Formularios.  
* Validaciones.  
* Protección CSRF.  
* Sistema de rutas y vistas.

PostgreSQL será la base de datos relacional de la aplicación, cumpliendo el requisito obligatorio del proyecto.

Bootstrap permitirá construir una interfaz funcional y adaptable sin introducir un framework frontend adicional.

# **7\. Organización interna del proyecto**

Se propone dividir la aplicación Django en las siguientes aplicaciones internas:

| Aplicación | Responsabilidad |
| :---- | :---- |
| accounts | Usuarios y autenticación. |
| domains | Registro y gestión de dominios. |
| certificates | Comprobaciones TLS y gestión de resultados. |
| notifications | Envío y registro de notificaciones. |

También existirán directorios generales para:

* Configuración del proyecto.  
* Plantillas HTML.  
* Archivos estáticos.  
* Pruebas automatizadas.  
* Documentación.

La estructura definitiva se concretará durante la configuración inicial del repositorio.

# **8\. Modelo de datos inicial**

Se proponen las siguientes entidades principales para PostgreSQL.

## **8.1. User**

Representa a los usuarios de la aplicación.

Se utilizará el modelo de usuarios de Django, ampliándolo únicamente si resulta necesario.

## **8.2. Domain**

Representa los dominios registrados.

Información propuesta:

* Identificador.  
* Usuario propietario.  
* Nombre del dominio.  
* Puerto de comprobación.  
* Fecha de registro.  
* Estado de supervisión.

## **8.3. Certificate**

Representa la información actual del certificado detectado para un dominio o endpoint.

Información propuesta:

* Identificador.  
* Dominio asociado.  
* Emisor.  
* Nombre común.  
* Fecha de inicio de validez.  
* Fecha de caducidad.  
* Huella digital del certificado.  
* Última información obtenida.

## **8.4. CertificateCheck**

Almacena el historial de comprobaciones.

Información propuesta:

* Identificador.  
* Dominio asociado.  
* Fecha de comprobación.  
* Resultado.  
* Información del certificado detectado.  
* Mensaje de error, si existe.

## **8.5. Notification**

Registra las notificaciones enviadas.

Información propuesta:

* Identificador.  
* Dominio asociado.  
* Usuario destinatario.  
* Tipo de notificación.  
* Fecha de envío.  
* Resultado del envío.

## **8.6. NotificationConfig**

Almacena las preferencias de notificación de los usuarios.

Información propuesta:

* Usuario asociado.  
* Dirección de correo electrónico.  
* Umbrales de aviso configurados.  
* Estado de las notificaciones.

Este modelo es una propuesta inicial y deberá revisarse durante el diseño detallado de la base de datos.

# **9\. Seguridad**

La seguridad será un aspecto importante del proyecto.

Se tendrán en cuenta las siguientes medidas:

* Autenticación mediante Django.  
* Protección de rutas privadas.  
* Separación de los datos de cada usuario.  
* Validación de los dominios introducidos.  
* Protección frente a CSRF.  
* Uso de variables de entorno para almacenar secretos.  
* No almacenar contraseñas en texto plano.  
* Configuración segura de conexiones a PostgreSQL.  
* Uso de HTTPS en producción.  
* Protección frente a accesos no autorizados.  
* Restricción de las conexiones realizadas durante las comprobaciones TLS.

Especialmente, se deberá evitar que la funcionalidad de comprobación de certificados pueda utilizarse para realizar conexiones arbitrarias a redes privadas o servicios internos.

Se aplicarán controles frente a vulnerabilidades de tipo SSRF.

# **10\. Pruebas automatizadas**

El proyecto deberá incluir tres niveles de pruebas.

## **10.1. Tests unitarios del backend**

Se utilizará Pytest junto con pytest-django.

Se probarán aspectos como:

* Modelos.  
* Validaciones.  
* Gestión de dominios.  
* Procesamiento de certificados.  
* Cálculo de días restantes.  
* Clasificación de estados.  
* Generación de notificaciones.  
* Prevención de avisos duplicados.

## **10.2. Tests unitarios del frontend**

Se utilizará Vitest para probar las funciones JavaScript que se desarrollen.

Por ejemplo:

* Validaciones de formularios.  
* Formato de fechas.  
* Cálculo de días restantes.  
* Filtros de información.  
* Funciones auxiliares de la interfaz.

## **10.3. Tests End-to-End**

Se utilizará Playwright para comprobar flujos completos de la aplicación.

Ejemplos:

* Registro de un usuario.  
* Inicio de sesión.  
* Registro de un dominio.  
* Solicitud de una comprobación.  
* Visualización de los resultados.  
* Consulta del historial.  
* Configuración de notificaciones.

Las pruebas que dependan de conexiones TLS externas o servicios de correo deberán utilizar mecanismos controlados para evitar que los tests dependan de servicios externos inestables.

# **11\. Despliegue**

La aplicación se desplegará en Render.

El despliegue incluirá:

* Aplicación Django.  
* Base de datos PostgreSQL.  
* Configuración de variables de entorno.  
* Configuración de correo electrónico.  
* Ejecución de migraciones.  
* Configuración de tareas periódicas.  
* Acceso mediante una URL pública.

Se incluirá un fichero `.env.example` con las variables necesarias para ejecutar el proyecto, sin incluir secretos reales.

# **12\. Desarrollo asistido por inteligencia artificial**

El proyecto se desarrollará mediante un flujo de trabajo de Vibe Coding.

Se utilizarán herramientas de IA para ayudar en:

* Diseño de arquitectura.  
* Generación de código.  
* Implementación de funcionalidades.  
* Creación de pruebas.  
* Detección y resolución de errores.  
* Refactorización.  
* Documentación.

El equipo deberá revisar y comprender el código generado por IA.

No se aceptará código que los integrantes no puedan explicar o justificar durante la defensa.

También se documentarán las decisiones técnicas relevantes, los prompts utilizados y las correcciones realizadas durante el desarrollo.

# **13\. Documentación del repositorio**

El repositorio de GitHub deberá incluir documentación en Markdown.

Como mínimo:

* `README.md`: presentación y puesta en marcha del proyecto.  
* `docs/requirements.md`: requisitos funcionales y no funcionales.  
* `docs/architecture.md`: arquitectura y stack tecnológico.  
* `docs/database.md`: modelo de datos y relaciones.  
* `docs/testing.md`: estrategia y ejecución de pruebas.  
* `docs/deployment.md`: instrucciones de despliegue.  
* `.env.example`: ejemplo de variables de entorno.

La documentación deberá mantenerse actualizada conforme evolucione el proyecto.

# **14\. Planificación del desarrollo**

Se propone la siguiente planificación orientativa:

| Fase | Trabajo |
| :---- | :---- |
| 1\. Análisis | Requisitos y especificación funcional. |
| 2\. Diseño | Arquitectura, base de datos y pantallas. |
| 3\. Configuración | Django, PostgreSQL y GitHub. |
| 4\. Desarrollo principal | Usuarios, dominios y certificados. |
| 5\. Monitorización | Comprobaciones manuales y automáticas. |
| 6\. Punto adicional | Integración con correo electrónico. |
| 7\. Testing | Pruebas unitarias y E2E. |
| 8\. Despliegue | Publicación en Render. |
| 9\. Documentación | Documentación técnica y preparación de la defensa. |

Se priorizará disponer de una versión funcional lo antes posible para poder dedicar tiempo suficiente a las pruebas, la corrección de errores y el despliegue.

# **15\. Criterios de éxito**

Se considerará que CertiWatch cumple sus objetivos cuando:

1. Un usuario pueda registrarse e iniciar sesión.  
2. Pueda registrar y gestionar dominios.  
3. La aplicación pueda consultar certificados TLS reales.  
4. Se pueda obtener y almacenar información de los certificados.  
5. Se pueda consultar el estado y la fecha de caducidad.  
6. Se pueda consultar el historial de comprobaciones.  
7. Se ejecuten comprobaciones periódicas.  
8. Se identifiquen los certificados próximos a caducar.  
9. Se envíen notificaciones reales por correo electrónico.  
10. La aplicación esté desplegada y accesible públicamente.  
11. Los tests automatizados estén implementados y funcionen.  
12. La documentación técnica esté disponible en el repositorio.

# **16\. Decisiones pendientes**

Aunque el proyecto ya está seleccionado, todavía deben concretarse algunas decisiones durante el análisis y diseño:

* Definición exacta de las pantallas.  
* Modelo de datos definitivo.  
* Gestión de dominios, subdominios y endpoints.  
* Puerto de comprobación y configuración de conexiones.  
* Frecuencia de las comprobaciones automáticas.  
* Tecnología para ejecutar tareas programadas.  
* Configuración de destinatarios y preferencias de correo.  
* Política de conservación del historial.  
* Roles y permisos definitivos.  
* Configuración final del despliegue.

Estas decisiones deberán tomarse antes o durante la implementación de los módulos correspondientes.

---

# **17\. Resumen ejecutivo**

**CertiWatch** es una aplicación web para la gestión y supervisión de dominios y certificados digitales SSL/TLS.

Permitirá registrar dominios, consultar sus certificados, comprobar su validez, controlar sus fechas de caducidad y mantener un historial de comprobaciones.

Su punto adicional obligatorio será la integración con correo electrónico, mediante la cual se enviarán notificaciones automáticas cuando los certificados estén próximos a caducar o hayan caducado.

El proyecto se desarrollará utilizando Python, Django y PostgreSQL, con una arquitectura monolítica y una interfaz basada en Django Templates y Bootstrap.

Se incorporarán pruebas unitarias en cliente y servidor, pruebas End-to-End con Playwright, documentación técnica en Markdown y despliegue en producción.

El objetivo es construir una herramienta útil para administradores de sistemas, técnicamente sólida, segura y suficientemente completa para demostrar los conocimientos adquiridos durante el desarrollo del proyecto.

&nbsp;