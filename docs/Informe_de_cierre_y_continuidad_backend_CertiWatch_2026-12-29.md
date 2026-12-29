# **Informe de cierre y continuidad del backend de CertiWatch**

**Fecha:** 29 de diciembre de 2026  
**Proyecto:** CertiWatch  
**Tipo de documento:** Informe de cierre de fase y continuidad del desarrollo  
**Destinatarios:** Bryan, Xiomara y Fred  
**Rama de referencia:** `develop`  
**Commit de referencia:** `4aee1b3`  
**Repositorio:** `bryan-paucar/CertiWatch`  
**Estado general:** Fase principal del backend de dominios y certificados integrada en `develop`. CertiWatch **no está terminado**: autenticación, interfaz común, dashboard, automatización, notificaciones, pruebas E2E y despliegue siguen pendientes.

---

## **1. Objetivo del informe**

Este informe cierra la fase principal de desarrollo del backend de dominios y certificados y fija el punto desde el que retomarlo. Complementa el informe del 28 de diciembre sin modificarlo y no sustituye a la definición del proyecto, a `technical-decisions.md` ni al contrato técnico de integración.

«Cierre» significa que las funcionalidades descritas en el apartado 2 están integradas y no hay, en este momento, una nueva tarea de implementación definida para ellas. No significa que el backend no pueda requerir correcciones durante la integración.

## **2. Estado general del backend**

### **2.1. Gestión de dominios**

* Listado, búsqueda por hostname, creación, consulta, edición y eliminación.
* Cada dominio pertenece a un usuario; las vistas requieren autenticación y filtran por propietario.
* El hostname se valida y normaliza a minúsculas; la combinación usuario, hostname y puerto es única.
* `is_active` indica si la supervisión está activa. El modelo admite puertos de 1 a 65535, pero el servicio TLS solo autoriza el 443.

### **2.2. Comprobaciones TLS**

`certificates.services.check_domain()` es el único servicio central. Exige un `Domain` guardado, reserva la comprobación, valida hostname y puerto, resuelve DNS, conecta a una IP validada usando el hostname original para SNI y validación, extrae y clasifica el certificado y registra el resultado.

La ejecución es síncrona. El tiempo límite de conexión y negociación es de 5 segundos por dirección; la resolución DNS no tiene un límite propio en el servicio.

### **2.3. Gestión y persistencia de certificados**

* `Certificate` guarda como máximo el certificado actual conocido de cada dominio.
* Solo una comprobación satisfactoria lo crea o actualiza; un fallo no lo sobrescribe.
* La persistencia es transaccional, con bloqueo del dominio: un resultado más antiguo no reemplaza a uno más reciente y, si el dominio cambia durante la comprobación, se registra `check_error`.
* Los errores de base de datos se propagan.

### **2.4. Historial de comprobaciones**

Cada comprobación autorizada genera un `CertificateCheck` con resultado, estado del certificado cuando se conoce, datos obtenidos o mensaje de error, ordenado del más reciente al más antiguo. La comprobación manual se solicita mediante POST con protección CSRF y la página de historial muestra el certificado actual y los intentos anteriores.

### **2.5. Limitación de frecuencia compartida**

Intervalo mínimo de **60 segundos por dominio** (`CERTIFICATE_CHECK_MIN_INTERVAL_SECONDS`), común a cualquier llamada a `check_domain()`. `CertificateCheckThrottle` reserva el inicio de forma atómica antes de cualquier operación de red. El rechazo lanza `CheckRateLimitError` con `retry_after_seconds` y no crea historial. Una comprobación autorizada que después falla consume igualmente la reserva, incluido el rechazo por hostname o puerto no válido.

### **2.6. Validaciones de seguridad y protección SSRF**

* Validación del hostname y restricción al puerto 443 dentro del servicio.
* Validación de todas las direcciones resueltas, IPv4 e IPv6, incluidas las IPv4 mapeadas en IPv6.
* Rechazo de toda la resolución si alguna dirección no es pública.
* Conexión a la IP ya validada, sin una segunda resolución DNS.
* Contexto TLS predeterminado de Python, con verificación de cadena y hostname.

### **2.7. Comportamientos a tener en cuenta en la integración**

Observaciones obtenidas por revisión del código. Las cuatro quedan **aceptadas como comportamientos actuales conocidos** y como decisiones de integración pendientes de evolución, no como defectos que deban corregirse inmediatamente.

* **No se requiere modificar ahora el servicio TLS.**
* Frontend y notificaciones deben tener en cuenta estas particularidades.
* Cualquier evolución futura requiere una tarea técnica justificada, pruebas y revisión.
* `check_error` no debe interpretarse automáticamente como certificado caducado.
* `Certificate.status` no debe considerarse un indicador actualizado en tiempo real.

| Comportamiento actual | Efecto para frontend y notificaciones |
| :---- | :---- |
| Si la negociación TLS falla porque el certificado ha caducado, se registra `check_error`, sin estado ni datos del certificado, y no se actualiza `Certificate`. | Un certificado caducado no aparece necesariamente como `expired`. La caducidad conocida puede deducirse de `Certificate.valid_until`, si existe una comprobación anterior satisfactoria. |
| Un fallo de validación registra `invalid` en `CertificateCheck.certificate_status`, pero no modifica `Certificate.status`. | Para conocer el último intento hay que consultar el historial, no solo `Certificate`. |
| `Certificate.status` se calcula al comprobar y no cambia por el paso del tiempo. | Los avisos y el dashboard no deben tratarlo como un cálculo en tiempo real. |
| No se ha encontrado lógica que elimine el certificado actual al editar el hostname o el puerto de un dominio. | El certificado mostrado puede corresponder a la configuración anterior hasta una nueva comprobación satisfactoria. |

## **3. Pruebas y verificaciones**

### **3.1. Pruebas ejecutadas en esta sesión**

Ejecutadas el 29 de diciembre sobre `4aee1b3`, con `.venv\Scripts\python.exe`:

| Comprobación | Resultado |
| :---- | :---- |
| `python -m pytest -q -p no:cacheprovider` | 105 pruebas y 57 subpruebas superadas. |
| `manage.py check` | Sin incidencias. |
| `manage.py makemigrations --check --dry-run` | Sin cambios detectados. |

### **3.2. Cobertura funcional de las pruebas existentes (revisión)**

El reparto se obtuvo al recopilar la suite: 64 pruebas de `certificates` y 41 de `domains`. La descripción se basa principalmente en la revisión de los nombres de las pruebas, no en una auditoría de cada aserción. **No se ha medido la cobertura de líneas ni de ramas.**

| Área | Aspectos cubiertos |
| :---- | :---- |
| Dominios | Modelo, formulario, unicidad, CRUD, búsqueda y aislamiento entre usuarios. |
| Modelos de certificados | Estados, campos, relaciones, orden del historial y borrado en cascada. |
| Servicio TLS | Direcciones no públicas, IPv4/IPv6, SNI, errores DNS, de conexión y de validación, extracción, clasificación y concurrencia. |
| Limitación | Intervalo, independencia por dominio, rechazo sin red ni historial y reservas concurrentes. |
| Vistas de certificados | Autenticación, propiedad, CSRF, mensajes, historial y conservación del certificado. |

No se han identificado pruebas funcionales de `accounts` ni de `notifications`. No se han ejecutado pruebas de Vitest ni de Playwright.

### **3.3. Resultados históricos**

Para el PR #16 el equipo comunicó: 105 pruebas y 57 subpruebas superadas, migración aplicada en PostgreSQL, comprobación manual satisfactoria con `www.google.com` y un error de restablecimiento TLS con `example.com`, reproducido con `curl`. El contrato técnico recoge también 105 pruebas superadas.

La aplicación de migraciones y las comprobaciones contra servidores reales **no se han repetido en esta sesión**.

## **4. Integración**

### **4.1. Estado en `develop`**

| Entrega | Commit de integración | Contenido |
| :---- | :---- | :---- |
| PR #14 | `64a1639` | Gestión de dominios. |
| PR #16 | `1787be1` | Comprobaciones manuales, historial y limitación de frecuencia. |
| PR #19 | `ddaf4c2` | Informe de continuidad del 28 de diciembre. |
| PR #20 | `4aee1b3` | Contrato técnico de integración backend TLS y automatización. |

El PR #20 figura integrado en GitHub. Su contrato es `docs/Contrato_tecnico_integracion_backend_TLS_automatizacion_CertiWatch_2026-12-29.md` y conserva en su encabezado el estado «Propuesta técnica para integración».

La rama remota `feature/notification-email-service` (`62ac947`) no contiene commits ausentes de `develop`. No se observan en `origin` otras ramas de trabajo; esto no permite saber si existe trabajo local sin publicar.

### **4.2. Dependencias para frontend y autenticación**

* Las rutas actuales son `/admin/`, `/dominios/` y `/certificados/`. Las vistas privadas requieren sesión, pero no hay una ruta de inicio de sesión de la aplicación en `config/urls.py`.
* Usar el usuario configurado (`accounts.User`, `AUTH_USER_MODEL`) y mantener el filtrado por propietario.
* Conservar los contratos de rutas, formularios, POST y CSRF al integrar las plantillas.
* Distinguir entre resultado de la comprobación y estado del certificado.

### **4.3. Dependencias para notificaciones y automatización**

* Seleccionar únicamente `Domain.objects.filter(is_active=True)`; `check_domain()` no comprueba `is_active`.
* Invocar solo `check_domain()` y gestionar `CheckRateLimitError`, `ValueError` y errores de base de datos.
* Basar los avisos en datos persistidos, sin abrir conexiones adicionales.
* No interpretar un error de conexión como caducidad.
* Considerar las observaciones del apartado 2.7.

## **5. Trabajo pendiente de otras áreas**

| Área | Responsable | Pendiente |
| :---- | :---- | :---- |
| Frontend y autenticación | Xiomara | Registro, inicio y cierre de sesión, navegación, interfaz común, dashboard y pruebas JavaScript. |
| Notificaciones, correo y automatización | Fred | `Notification`, `NotificationConfig`, avisos de 30, 15 y 7 días y de caducidad, deduplicación, envío SMTP y tareas periódicas. |
| Integración conjunta y E2E | Coordinada; Fred apoya E2E y despliegue | Flujos completos entre aplicaciones, pruebas con Playwright y despliegue en Render. |

La aplicación `notifications` mantiene su estructura inicial. El correo está configurado con el backend de consola, por lo que no hay envío SMTP verificado. `DEBUG` está fijado a `True` en `config/settings.py`, de modo que la configuración de producción está pendiente.

## **6. Condiciones para retomar el desarrollo**

### **6.1. Comprobaciones al recibir cambios de frontend o notificaciones**

1. Partir de `develop` actualizado y revisar las diferencias del Pull Request.
2. Ejecutar la suite completa, `manage.py check` y la simulación de migraciones.
3. Revisar las migraciones nuevas, las relaciones y el uso de `AUTH_USER_MODEL`.
4. En frontend: autenticación real, propiedad de los datos, CSRF y conservación de las rutas.
5. En automatización: los criterios de aceptación del apartado 9 del contrato, con pruebas.
6. En notificaciones: preferencias, umbrales, huella del certificado y deduplicación según `technical-decisions.md`.

### **6.2. Responsabilidades del backend (Bryan)**

* Mantener dominios, certificados, comprobaciones TLS e historial.
* Apoyar la integración con los servicios y modelos existentes.
* Corregir los defectos que se detecten y abordar las evoluciones del apartado 2.7 solo mediante una tarea técnica justificada.

### **6.3. Lógica que no debe duplicarse ni modificarse sin justificación**

* No crear otra resolución DNS, conexión TLS, clasificación o persistencia de certificados.
* No crear un limitador paralelo ni eludir el existente.
* No debilitar los controles SSRF ni ampliar los puertos.
* No modificar `certificates/services.py`, `certificates/models.py` ni `certificates/migrations/` sin justificación técnica, pruebas y revisión.

## **7. Punto de reanudación**

### **7.1. Rama y commit confirmados**

`develop` en `4aee1b3c90456d96a9693299fc55e8d3c0a581c7`, igual que `refs/heads/develop` en `origin`, consultado directamente durante esta sesión.

### **7.2. Estado de trabajo conocido**

El commit inicial `582182e0e570a324613a9c68a674c1156dec0b27` contiene la primera versión del informe. Las modificaciones posteriores se incorporarán en un commit adicional de la misma rama `docs/backend-closure-report`, que se publicará antes de completar la revisión del Pull Request.

No se han modificado código de aplicación, modelos ni migraciones.

### **7.3. Próximos pasos recomendados**

1. Actualizar la rama `docs/backend-closure-report` con las modificaciones pendientes y completar la revisión del Pull Request antes de integrarlo.
2. Tener en cuenta las particularidades del apartado 2.7 al implementar el frontend y los avisos.
3. Continuar autenticación e interfaz, y automatización y notificaciones, sobre los contratos existentes.
4. Al integrar cada entrega, aplicar las comprobaciones del apartado 6.1.
5. Completar las pruebas de integración y E2E y preparar el despliegue.

Estos pasos son orientativos y no sustituyen las instrucciones de ChatGPT para cada tarea.

---

**Fin del documento.**
