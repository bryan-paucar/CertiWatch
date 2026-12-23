# **Informe de estado y continuidad del desarrollo de CertiWatch**

**Fecha:** 24 de diciembre de 2026  
**Proyecto:** CertiWatch  
**Tipo de documento:** Estado del proyecto e instrucciones de continuidad  
**Destinatarios:** Bryan, Xiomara y Fred  
**Rama de referencia:** `develop`  
**Estado general:** Implementación del servicio de comprobación TLS e historial integrada en `develop`, con pruebas automatizadas satisfactorias.

---

## **1\. Objetivo del informe**

Este documento recoge el estado actualizado de CertiWatch después de completar la implementación del servicio de comprobación TLS, los modelos de certificados y el historial de comprobaciones.

Su finalidad es dejar constancia de los avances realizados, las comprobaciones ejecutadas, las integraciones efectuadas en GitHub y las tareas que deben abordarse en las siguientes sesiones.

Este informe complementa las fuentes técnicas y organizativas del proyecto. No sustituye a la definición de CertiWatch, a `technical-decisions.md` ni a las normativas vigentes.

## **2\. Resumen ejecutivo**

Desde el informe anterior, fechado el 22 de diciembre de 2026, se han completado los siguientes avances:

* Revisión e implementación de los modelos `Certificate` y `CertificateCheck`.  
* Creación de la migración inicial de la aplicación `certificates`.  
* Implementación del servicio centralizado `check_domain()`.  
* Incorporación de controles de seguridad para las conexiones TLS.  
* Validación de certificados y hostname.  
* Clasificación del estado de los certificados.  
* Registro histórico de comprobaciones correctas y fallidas.  
* Protección frente a resultados concurrentes obsoletos.  
* Incorporación de pruebas automatizadas para modelos y servicio TLS.  
* Ejecución satisfactoria de las pruebas.  
* Integración de la funcionalidad mediante el Pull Request \#12.  
* Actualización de la rama local `develop` y sincronización con GitHub.

La rama `develop` contiene ahora la implementación inicial del modelo `Domain` y la funcionalidad de comprobación TLS con almacenamiento del certificado actual e historial.

**La funcionalidad de comprobación TLS está implementada, probada e integrada.** Todavía no está terminada la gestión funcional de dominios ni la integración de la comprobación manual con las vistas y la interfaz de usuario.

## **3\. Estado de GitHub y control de versiones**

### **3.1. Implementación de certificados y comprobación TLS**

Se trabajó en la rama:

`feature/tls-certificate-check`

Se incorporaron los siguientes archivos:

| Archivo | Cambio |
| :---- | :---- |
| `certificates/models.py` | Incorporación de los modelos `Certificate` y `CertificateCheck`. |
| `certificates/migrations/0001_initial.py` | Migración inicial de los modelos de certificados. |
| `certificates/services.py` | Servicio de comprobación TLS. |
| `certificates/test_models.py` | Pruebas automatizadas de los modelos. |
| `certificates/tests/test_services.py` | Pruebas automatizadas del servicio TLS. |

**Commit de trabajo:**

`850275f`

**Mensaje:**

`feat(certificates): implementar comprobación TLS e historial`

La rama se publicó en GitHub y se integró mediante el Pull Request \#12 hacia `develop`.

**Pull Request:** \#12  
**Estado:** Merged and closed.  
**Commit de integración en develop:** `78665ef`

La integración se realizó correctamente y GitHub confirmó que los cambios podían fusionarse sin conflictos.

### **3.2. Estado actual de Git**

Después de la integración, se ejecutaron:

```
git switch develop
git pull origin develop
git status
```

El resultado confirmó:

* Rama actual: `develop`.  
* Actualización mediante fast-forward.  
* Sincronización con `origin/develop`.  
* Árbol de trabajo limpio.  
* Ningún cambio pendiente de commit.

**Último commit de referencia en develop:**

`78665ef`

### **3.3. Ramas y respaldo pendientes de limpieza**

La rama `feature/tls-certificate-check` ya está integrada y no es necesaria para continuar el desarrollo.

Al finalizar esta sesión:

* La rama local `feature/tls-certificate-check` todavía existe.  
* La rama remota `origin/feature/tls-certificate-check` todavía existe.  
* Se conserva un `stash` creado como respaldo durante el trabajo anterior.

La eliminación de la rama local, la rama remota y la revisión del stash quedan pendientes. No afectan al estado integrado de `develop`.

## **4\. Estado de implementación del backend**

### **4.1. Aplicación `domains`**

El modelo `Domain` ya fue implementado, probado e integrado en `develop` en una entrega anterior.

Sin embargo, la funcionalidad completa de gestión de dominios todavía está pendiente.

Queda por desarrollar el backend necesario para:

* Registrar dominios.  
* Consultar los dominios registrados.  
* Modificar la información de un dominio.  
* Eliminar dominios.  
* Validar y normalizar los datos recibidos.  
* Respetar la propiedad de los dominios y el aislamiento entre usuarios.  
* Preparar las consultas necesarias para la interfaz.

No debe volver a implementarse el modelo `Domain` desde cero. Se utilizará el modelo existente y se respetarán las decisiones de `technical-decisions.md`.

### **4.2. Aplicación `certificates`**

Se encuentra implementada la primera parte funcional de esta aplicación.

**Modelo `Certificate`:**

Representa el certificado actual conocido para un dominio.

Contiene:

* Nombre común.  
* Emisor.  
* Fecha de inicio de validez.  
* Fecha de caducidad.  
* Huella SHA-256.  
* Estado del certificado.  
* Fecha de última actualización.

La relación con `Domain` es uno a uno.

**Modelo `CertificateCheck`:**

Conserva el historial de comprobaciones.

Contiene:

* Dominio comprobado.  
* Fecha y hora del intento.  
* Resultado de la comprobación.  
* Estado del certificado detectado, cuando existe información suficiente.  
* Datos del certificado obtenidos.  
* Mensaje de error, cuando corresponda.

Cada intento genera un registro independiente, incluso cuando la comprobación falla.

### **4.3. Servicio de comprobación TLS**

Se ha implementado:

`certificates/services.py`

El servicio principal es:

`check_domain(domain: Domain) -> CertificateCheck`

Sus responsabilidades incluyen:

* Validar el dominio y el puerto autorizado.  
* Resolver el hostname mediante DNS.  
* Validar las direcciones IPv4 e IPv6 obtenidas.  
* Bloquear direcciones no permitidas.  
* Conectarse directamente a una IP previamente validada.  
* Mantener el hostname original para SNI y validación TLS.  
* Establecer la conexión utilizando un contexto TLS con validación.  
* Obtener la información del certificado.  
* Calcular la huella digital SHA-256.  
* Clasificar el estado del certificado.  
* Registrar cada intento en el historial.  
* Actualizar el certificado actual cuando la comprobación obtiene información satisfactoria.  
* Evitar que una comprobación fallida sobrescriba el último certificado conocido.  
* Proteger la actualización frente a resultados concurrentes obsoletos.

### **4.4. Seguridad y limitaciones conocidas**

La implementación contempla controles para prevenir conexiones a destinos no permitidos y reducir el riesgo de SSRF y DNS rebinding.

Se han incorporado controles sobre:

* Hostname.  
* Puerto inicial autorizado: 443\.  
* Direcciones IPv4 e IPv6.  
* Direcciones privadas, loopback, link-local, multicast, reservadas y no especificadas.  
* Conexión a la dirección previamente validada.  
* SNI y validación del hostname.  
* Tiempos máximos de conexión.

**Limitación conocida:**

La función `getaddrinfo()` utilizada para la resolución DNS no dispone de un parámetro de timeout configurable en esta implementación. Esta limitación está documentada en el Pull Request.

La integración de la comprobación manual desde las vistas queda pendiente de disponer de la gestión de dominios, las rutas y la autenticación necesarias, así como de coordinar el mecanismo de limitación de frecuencia compartido.

## **5\. Pruebas y verificaciones realizadas**

### **5.1. Pruebas del servicio TLS**

Comando ejecutado:

```
python -m pytest certificates/tests/test_services.py --ds=config.settings -v
```

**Resultado:**

* 31 pruebas superadas.  
* 27 subpruebas superadas.

### **5.2. Pruebas de la aplicación certificates**

Comando ejecutado:

```
python -m pytest certificates --ds=config.settings -v
```

**Resultado:**

* 39 pruebas superadas.  
* 53 subpruebas superadas.

### **5.3. Comprobación de Django**

Comando ejecutado:

```
python manage.py check
```

**Resultado:**

`System check identified no issues (0 silenced).`

Las pruebas anteriores fueron ejecutadas en el entorno local y sus resultados se compartieron durante el desarrollo y la preparación del Pull Request.

No deben interpretarse como una validación completa de toda la aplicación.

Todavía quedan pendientes las pruebas de integración entre aplicaciones, vistas, formularios, interfaz, autenticación, notificaciones y pruebas E2E.

## **6\. Arquitectura y distribución de responsabilidades**

Se mantiene la arquitectura monolítica basada en Django y las cuatro aplicaciones principales:

| Aplicación | Responsabilidad |
| :---- | :---- |
| `accounts` | Usuarios y autenticación. |
| `domains` | Registro y gestión de dominios. |
| `certificates` | Comprobaciones TLS, certificados e historial. |
| `notifications` | Alertas, correos electrónicos y automatización. |

La distribución del trabajo continúa siendo:

| Integrante | Responsabilidades |
| :---- | :---- |
| Bryan | Backend de dominios, comprobaciones TLS, certificados e historial. |
| Xiomara | Frontend, usuarios, autenticación, dashboard, formularios y pruebas JavaScript. |
| Fred | Notificaciones, correo electrónico, automatizaciones, prevención de duplicados y apoyo en pruebas E2E y despliegue. |

La implementación TLS no modifica esta distribución.

Los cambios que afecten a varios módulos deberán coordinarse para mantener los contratos y responsabilidades de cada aplicación.

## **7\. Funcionalidades pendientes**

### **7.1. Responsabilidad de Bryan**

La siguiente prioridad es completar el backend de gestión de dominios.

Tareas:

1. Revisar el estado actual de la aplicación `domains`.  
2. Implementar las operaciones de gestión de dominios.  
3. Incorporar las validaciones necesarias.  
4. Garantizar que cada usuario acceda únicamente a sus propios dominios.  
5. Preparar las consultas y operaciones necesarias para la integración con las vistas.  
6. Coordinar la integración posterior con el servicio de comprobación TLS.

Después de completar esta parte, se abordará la integración de la comprobación manual desde la aplicación.

### **7.2. Responsabilidad de Xiomara**

Continúan dentro de su área de trabajo:

* Estructura común de plantillas.  
* Navegación.  
* Formularios.  
* Registro e inicio de sesión.  
* Dashboard.  
* Vistas y componentes de gestión de dominios.  
* Integración visual con los datos del backend.  
* Pruebas JavaScript con Vitest.

La integración deberá respetar los contratos de datos y permisos del backend.

### **7.3. Responsabilidad de Fred**

Continúan dentro de su área de trabajo:

* Servicio de envío de notificaciones por correo electrónico.  
* Configuración SMTP.  
* Modelo y preferencias de notificación.  
* Aplicación de los umbrales de 30, 15, 7 y 0 días.  
* Prevención de avisos duplicados.  
* Automatización de comprobaciones y notificaciones.  
* Pruebas del módulo.  
* Apoyo en pruebas E2E y despliegue.

El estado de su trabajo deberá coordinarse con las ramas y entregas correspondientes antes de realizar integraciones.

## **8\. Criterios para continuar el desarrollo**

Se mantienen las reglas establecidas en la documentación del proyecto:

* Trabajar desde `develop` actualizado.  
* Crear una rama específica para cada nueva funcionalidad.  
* No desarrollar directamente sobre `main` o `develop`.  
* Respetar las decisiones de `technical-decisions.md`.  
* Utilizar GitHub Copilot como asistente de implementación siguiendo las instrucciones técnicas.  
* Revisar los cambios antes de incorporarlos.  
* Ejecutar las pruebas correspondientes.  
* Utilizar commits con mensajes siguiendo Conventional Commits.  
* Integrar mediante Pull Requests.  
* Mantener la documentación alineada con el código.  
* No introducir cambios de arquitectura ni dependencias innecesarias.

## **9\. Punto exacto de continuidad**

El estado de referencia para retomar el desarrollo es el siguiente:

**Repositorio:** `bryan-paucar/CertiWatch`

**Rama activa:** `develop`

**Último commit de referencia:**

`78665ef`

**Estado Git:** sincronizada con `origin/develop`, sin cambios pendientes.

**Última entrega integrada:**

| Entrega | Referencia | Estado |
| :---- | :---- | :---- |
| Implementación TLS e historial | Pull Request \#12 | Integrada |
| Commit de trabajo TLS | `850275f` | Integrado |
| Commit de integración | `78665ef` | Integrado |

### **Primera tarea de la siguiente sesión**

Continuar con la implementación del backend de gestión de dominios.

Antes de comenzar:

1. Confirmar que se trabaja desde `develop`.  
2. Comprobar que está sincronizada con GitHub.  
3. Revisar las instrucciones de Copilot.  
4. Consultar el modelo `Domain` y sus decisiones técnicas.  
5. Crear una rama específica para la gestión de dominios.

No se debe volver a implementar el modelo `Domain` ni rehacer el servicio TLS que ya están integrados.

## **10\. Conclusión**

Durante esta etapa, CertiWatch ha avanzado desde la implementación inicial del modelo `Domain` hasta disponer también de un servicio funcional de comprobación TLS, almacenamiento del certificado actual e historial de comprobaciones.

La implementación TLS ha sido probada y posteriormente integrada en `develop` mediante el Pull Request \#12.

La rama de referencia se encuentra actualizada y limpia en el entorno local.

El siguiente bloque de desarrollo será completar la gestión de dominios en el backend. Una vez disponible esta funcionalidad y coordinadas las dependencias con autenticación e interfaz, se podrá integrar la comprobación manual TLS desde la aplicación.

**Este informe representa el estado del proyecto a fecha de 24 de diciembre de 2026\. Cualquier avance posterior deberá incorporarse a una nueva actualización de continuidad.**

---

**Fin del documento.**

&nbsp;