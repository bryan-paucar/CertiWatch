# **Informe de estado y continuidad del desarrollo de CertiWatch**

**Fecha:** 28 de diciembre de 2026  
**Proyecto:** CertiWatch  
**Tipo de documento:** Informe de estado y continuidad del desarrollo  
**Destinatarios:** Bryan, Xiomara y Fred  
**Rama de referencia:** `develop`  
**Repositorio:** `bryan-paucar/CertiWatch`  
**Estado general:** Gestión de dominios, servicio TLS y comprobaciones manuales integrados en `develop`; autenticación completa, automatización, notificaciones e interfaz común pendientes.

---

## **1. Objetivo del informe**

Este informe recoge el estado de CertiWatch a 28 de diciembre de 2026 y establece un punto de referencia para continuar el desarrollo. Actualiza el informe del 26 de diciembre sin modificarlo y distingue el código integrado, los resultados históricos comunicados y las comprobaciones realizadas durante su elaboración.

No sustituye a la definición del proyecto, las decisiones técnicas ni la metodología vigente. Las tareas propuestas para la siguiente fase son una secuencia orientativa, no nuevas decisiones técnicas ni funcionalidades ya implementadas.

## **2. Resumen ejecutivo**

La gestión de dominios y el servicio centralizado de comprobación TLS ya estaban integrados. Desde el informe anterior se ha completado también la solicitud manual de comprobaciones, con consulta del certificado actual e historial y una limitación compartida de frecuencia.

La integración funcional se incorporó mediante el Pull Request #16. Posteriormente, los Pull Requests #17 y #18 actualizaron el procedimiento documental y las responsabilidades de ChatGPT, Copilot y el equipo. La referencia comprobada de `develop` es `3546422`.

El proyecto dispone de un modelo de usuario personalizado y protege las vistas existentes, pero todavía no tiene integrado un flujo completo de registro e inicio de sesión. Tampoco se encuentran implementados en `develop` el dashboard, las comprobaciones periódicas, las notificaciones por correo ni sus preferencias y deduplicación. Las plantillas existentes son iniciales.

## **3. Estado de GitHub y control de versiones**

### **3.1. Estado comprobado**

Antes de crear este informe se comprobó:

* La rama local activa era `develop` y el árbol de trabajo estaba limpio.
* El HEAD local de `develop` y la referencia local `origin/develop` apuntaban a `3546422`.
* La consulta directa de las ramas de `origin` devolvió igualmente `3546422` para `develop`. Por tanto, ambas referencias coincidían en ese momento; no se ejecutó `fetch` ni se actualizaron referencias locales.
* Los Pull Requests #16 y #17 figuran como integrados y cerrados en GitHub. El historial confirma también la integración del #18.

El presente informe se crea después de esa comprobación: es un archivo nuevo local, pendiente de revisión e integración, y no forma parte del commit `3546422`.

### **3.2. Historial posterior al estado del informe anterior**

| Entrega | Commit de trabajo | Commit de integración | Contenido |
| :---- | :---- | :---- | :---- |
| PR #15 | `db8afab` | `3b42025` | Incorporación del informe del 26 de diciembre y de `technical-decisions.md`. |
| PR #16 | `e87dcef` | `1787be1` | Comprobaciones manuales TLS y limitación de frecuencia. |
| PR #17 | `4b0ec58` | `d8d658a` | Actualización de la política documental y de ramas. |
| PR #18 | `40b09f6` | `3546422` | Aclaración del flujo de trabajo documental. |

El historial también contiene el commit `ae8c262`, que eliminó `technical-decisions.md`; el documento fue incorporado nuevamente por `db8afab` y está presente en el `develop` comprobado. El informe fechado el 26 de diciembre se integró mediante el PR #15 el día 27.

### **3.3. Ramas temporales**

La consulta directa a `origin` mostró únicamente `develop`, `main` y `feature/notification-email-service`. Por ello, las ramas remotas `feature/manual-certificate-checks`, `docs/update-documentation-workflow` y `docs/clarify-documentation-workflow` ya no aparecían en el remoto al efectuar la consulta. Tampoco figuraban como ramas locales.

Persistían referencias locales de seguimiento `origin/...` para esas ramas, desactualizadas respecto a la consulta directa. Su presencia no demuestra que las ramas sigan existiendo en GitHub. No se eliminó ni actualizó ninguna referencia durante esta tarea. La existencia de `feature/notification-email-service` no demuestra que contenga una funcionalidad integrada en `develop`.

## **4. Funcionalidades implementadas e integradas**

### **4.1. Gestión de dominios**

El PR #14 integró el CRUD de dominios: listado, creación, consulta, edición y eliminación, así como la búsqueda por hostname. `Domain` pertenece a un usuario, normaliza el hostname a minúsculas y establece la unicidad por propietario, hostname y puerto.

`DomainForm` aplica las validaciones correspondientes y no permite elegir el propietario: este se asigna desde la petición autenticada. Las vistas requieren autenticación y filtran los dominios por propietario; las rutas, formularios y plantillas HTML iniciales están incorporados a Django.

El modelo admite puertos entre 1 y 65535, pero la política inicial del servicio TLS autoriza únicamente el puerto 443. Las plantillas de dominios todavía deben integrarse en la interfaz visual común.

### **4.2. Modelos y servicio TLS**

`Certificate` conserva, como máximo, el certificado actual conocido de cada dominio, con sus datos de identificación, validez, huella y estado. `CertificateCheck` guarda el historial asociado directamente al dominio, incluidos los resultados y errores de las comprobaciones.

El servicio centralizado `certificates.services.check_domain()` valida el dominio y el puerto, resuelve y valida las direcciones de destino, conecta a una IP validada y utiliza el hostname original para SNI y validación TLS. Mantiene controles frente a SSRF y registra el resultado de las comprobaciones autorizadas.

Una comprobación satisfactoria puede crear o actualizar el certificado actual; una comprobación fallida conserva el historial sin sobrescribir la última información válida conocida. Un error de conexión no equivale por sí mismo a un certificado caducado. El servicio también evita que un resultado anterior sobrescriba información más reciente.

### **4.3. Comprobaciones manuales**

El PR #16 integró la solicitud manual desde el detalle del dominio y la página de historial. La operación utiliza `check_domain()`, requiere autenticación y acceso al dominio propio, se realiza mediante POST con protección CSRF y muestra el resultado o el aviso correspondiente. La página permite consultar el certificado actual conocido y las comprobaciones históricas.

El servicio aplica un intervalo mínimo de **60 segundos por dominio**, compartido por cualquier invocación manual o automática que utilice `check_domain()`. `CertificateCheckThrottle` guarda el inicio de la última comprobación autorizada y la reserva se realiza de forma transaccional antes de la conexión de red.

Cuando se alcanza el límite, `CheckRateLimitError` comunica los segundos restantes. La vista manual muestra una advertencia; el rechazo no genera una nueva entrada en `CertificateCheck`. Las futuras tareas automáticas deberán gestionar la misma excepción. El mecanismo compartido está implementado, pero esto no significa que exista ya una tarea periódica.

### **4.4. Actualización documental**

El PR #17 actualizó tres documentos:

* `.github/copilot-instructions.md`.
* `docs/Metodologia_de_trabajo_y_coordinacion_ChatGPT_GitHub_Copilot_CertiWatch_2026-12-23.md`.
* `docs/technical-decisions.md`.

Esta entrega precisó, entre otros aspectos, el papel de GitHub como fuente oficial versionada, el uso de ramas `feature/*`, `fix/*` y `docs/*` y la integración conjunta del código y su documentación directamente relacionada.

El PR #18 integró el commit de trabajo `40b09f6` mediante `3546422`. Además de los tres archivos anteriores, actualizó `docs/Normativa_de_uso_de_GitHub_Copilot_y_Copilot_Spaces_CertiWatch_2026-12-21.md`.

La distribución vigente establece que ChatGPT dirige las decisiones técnicas y documentales, determina el contenido e instrucciones y revisa el resultado; Copilot ejecuta habitualmente los cambios directamente en los archivos; y el equipo supervisa, realiza las operaciones Git, revisa y aprueba los Pull Requests y actualiza las copias externas cuando corresponda.

## **5. Pruebas y verificaciones**

### **5.1. Resultados históricos comunicados para el PR #16**

El equipo comunicó los siguientes resultados de la integración:

| Comprobación | Resultado comunicado |
| :---- | :---- |
| Pruebas de certificados | 64 pruebas superadas. |
| Pruebas de dominios | 41 pruebas superadas. |
| Suite completa | 105 pruebas y 57 subpruebas superadas. |
| `manage.py check` | Correcto. |
| Simulación de migraciones | Sin cambios pendientes. |
| Migración | Aplicada en PostgreSQL. |
| Comprobación manual con `www.google.com` | Satisfactoria. |
| Comprobación con `example.com` | Error de restablecimiento TLS, también reproducido con `curl`. |

El resultado de `example.com` se registra como una incidencia observada en esa comprobación, no como una demostración de que su certificado estuviera caducado ni como una conclusión general sobre el servicio.

Estos resultados son **históricos y comunicados**; durante la elaboración de este informe no se repitieron las pruebas automatizadas, `manage.py check`, la simulación o aplicación de migraciones ni las conexiones TLS manuales. La revisión de archivos y de Git no sustituye esas ejecuciones.

### **5.2. Comprobaciones realizadas para este informe**

Se consultaron las fuentes y el código de las aplicaciones, el historial y las referencias locales de Git, las ramas existentes directamente en `origin` y los datos de los PR #16 y #17 en GitHub. Esto permite constatar su integración y describir el código presente, pero no verificar de nuevo los resultados históricos ni garantizar el funcionamiento completo de la aplicación.

## **6. Estado de las aplicaciones Django**

| Aplicación | Estado en `develop` |
| :---- | :---- |
| `accounts` | Modelo `User` basado en `AbstractUser` y configurado como modelo de usuario. No se encuentran implementados en la aplicación los flujos propios de registro e inicio o cierre de sesión. |
| `domains` | Modelo, formulario, CRUD, búsqueda, permisos por propietario y plantillas iniciales integrados. |
| `certificates` | Modelos de certificado, historial y limitación; servicio TLS; vistas y plantillas iniciales para comprobación manual e historial integrados. |
| `notifications` | Aplicación creada, pero sus archivos de modelos y vistas siguen siendo estructuras iniciales; no se encuentran integrados los modelos ni el servicio de notificaciones. |

Las rutas principales incluyen administración, dominios y certificados. Las vistas privadas redirigen a `/accounts/login/`, pero `config/urls.py` no incorpora actualmente una ruta de autenticación de la aplicación. La protección de vistas ya existe; la integración completa del acceso continúa pendiente.

## **7. Responsabilidades de implementación**

| Integrante | Área principal |
| :---- | :---- |
| Bryan | Dominios, certificados, comprobaciones TLS e historial. |
| Xiomara | Usuarios, autenticación, frontend, navegación y dashboard. |
| Fred | Notificaciones, correo electrónico y automatización; apoyo en pruebas End-to-End y despliegue. |

La distribución organiza la implementación y la coordinación entre módulos. La dirección técnica y los contratos comunes siguen correspondiendo a ChatGPT.

## **8. Funcionalidades y verificaciones pendientes**

* **Usuarios y autenticación:** completar registro, inicio y cierre de sesión, rutas, plantillas y navegación; conectar la redirección de las vistas protegidas con el acceso real.
* **Frontend:** integrar las plantillas actuales de dominios y certificados con una estructura visual y navegación comunes, estilos, formularios y mensajes.
* **Dashboard:** implementar la vista general de dominios, certificados, vencimientos y comprobaciones, respetando la propiedad de los datos.
* **Automatización:** implementar las comprobaciones periódicas y reutilizar el servicio centralizado y su limitación compartida, gestionando `CheckRateLimitError`.
* **Notificaciones:** implementar y conectar los modelos `Notification` y `NotificationConfig`, las preferencias, los avisos de 30, 15 y 7 días y de caducidad, el registro de envíos y la prevención de duplicados conforme a las decisiones técnicas.
* **Correo:** completar la configuración SMTP y verificar el envío real. La configuración actual contiene una configuración declarada para correo en consola durante el desarrollo; no acredita el envío SMTP.
* **Pruebas:** ampliar progresivamente las pruebas de integración entre aplicaciones, autenticación, automatización y notificaciones; incorporar las pruebas frontend con Vitest y los flujos End-to-End con Playwright. Existen pruebas de vistas que cubren la integración manual entre dominios y certificados, por lo que esa parte no debe presentarse como ausente.
* **Despliegue:** preparar y comprobar la configuración de producción, PostgreSQL, variables de entorno, migraciones, tareas periódicas y publicación en Render. El despliegue no se ha verificado en este informe.
* **Documentación de entrega:** completar las instrucciones y documentos técnicos que exige el proyecto conforme avance la implementación, sin confundir los archivos previstos en las fuentes con archivos ya existentes.

## **9. Siguiente fase de desarrollo**

Como secuencia orientativa para la dirección técnica:

1. **Autenticación e interfaz básica:** completar el acceso de usuarios y conectar las rutas protegidas; integrar visualmente las plantillas de dominios y certificados ya disponibles. Esto permitirá recorrer desde la interfaz los flujos que hoy dependen de una sesión autenticada.
2. **Dashboard e integración funcional:** aprovechar los modelos y resultados existentes para mostrar información por usuario y comprobar conjuntamente acceso, dominios, certificado actual e historial.
3. **Automatización y notificaciones:** desarrollar las tareas periódicas sobre `check_domain()`, gestionar su límite compartido y conectar los avisos, preferencias, deduplicación y correo conforme a los contratos documentados. Estas áreas pueden prepararse en paralelo con la interfaz, coordinando sus dependencias.
4. **Verificación integral y despliegue:** ampliar las pruebas de integración, frontend y End-to-End, comprobar correo y automatización y preparar el despliegue y la documentación de entrega.

Esta secuencia no cambia las decisiones vigentes ni sustituye las instrucciones concretas que prepare ChatGPT para cada tarea.

## **10. Copilot Spaces y copias de referencia**

La normativa describe instrucciones y fuentes para el Copilot Space, pero no se dispone de evidencia verificable de que su revisión del 28 de diciembre se haya guardado efectivamente en el espacio. La actualización y comprobación de sus instrucciones y fuentes permanece **pendiente de comprobación**.

Las instrucciones del Space son independientes de `.github/copilot-instructions.md`. No se presume sincronización automática entre GitHub, Copilot Spaces, Google Drive y las fuentes de ChatGPT; las copias deberán comprobarse y actualizarse cuando corresponda.

## **11. Conclusión y punto exacto de continuidad**

La base integrada en `develop` incluye la gestión de dominios, los modelos y el servicio TLS, y la comprobación manual con historial y limitación compartida. Los resultados comunicados para el PR #16 son satisfactorios en los términos recogidos, con la incidencia TLS indicada para `example.com`; no se han vuelto a ejecutar para este informe.

**Punto de referencia comprobado:** `develop` en `3546422`, coincidente con la rama `develop` consultada directamente en `origin` antes de crear este archivo. El informe del 26 de diciembre describía correctamente su momento histórico, pero su siguiente prioridad —integrar las comprobaciones manuales— ya fue completada mediante el PR #16.

El siguiente trabajo debe continuar desde las funcionalidades pendientes, especialmente autenticación e integración visual, y coordinar automatización y notificaciones con el servicio existente. Este informe queda pendiente de revisión por ChatGPT y de su posterior integración mediante el procedimiento documental y de ramas vigente.

---

**Fin del documento.**
