# **Contrato técnico de integración: backend TLS y automatización — CertiWatch**

**Fecha:** 29 de diciembre de 2026  
**Estado:** Propuesta técnica para integración  
**Módulos implicados:** `domains`, `certificates`, `notifications`

## **1\. Objetivo**

Establecer las condiciones técnicas que debe respetar la automatización de CertiWatch para ejecutar comprobaciones periódicas de certificados TLS utilizando el servicio existente.

La automatización no debe duplicar la lógica de resolución DNS, conexión TLS, validación de certificados ni persistencia de resultados.

## **2\. Responsabilidades**

| Componente | Responsabilidad |
| :---- | :---- |
| `domains` | Almacenar los dominios registrados y su estado de actividad. |
| `certificates` | Ejecutar comprobaciones TLS, aplicar el límite de frecuencia y guardar resultados. |
| `notifications` | Gestionar las notificaciones derivadas de los resultados. |
| Automatización | Seleccionar dominios activos y programar las comprobaciones. |

## **3\. Servicio central de comprobación**

El único punto de entrada autorizado para ejecutar comprobaciones es:

```
from certificates.services import check_domain

check = check_domain(domain)
```

El argumento debe ser una instancia de `Domain` guardada en la base de datos.

El servicio realiza las siguientes operaciones:

1. Valida el dominio.  
2. Reserva la comprobación mediante el limitador compartido.  
3. Resuelve las direcciones DNS.  
4. Aplica las restricciones de seguridad de direcciones IP.  
5. Establece la conexión TLS.  
6. Extrae y clasifica los datos del certificado.  
7. Registra el resultado en `CertificateCheck`.  
8. Actualiza `Certificate` cuando existe un resultado satisfactorio que corresponde conservar.

**Prohibición:** la automatización no debe implementar una segunda función de comprobación TLS ni conectarse directamente al dominio para obtener certificados.

## **4\. Selección de dominios**

La automatización debe seleccionar exclusivamente dominios activos:

```
from domains.models import Domain

domains = Domain.objects.filter(is_active=True)
```

La selección de dominios es responsabilidad de la automatización, no de `check_domain()`.

El servicio no comprueba por sí mismo el valor de `is_active`.

## **5\. Gestión del límite de frecuencia**

El servicio utiliza `CertificateCheckThrottle` para controlar el intervalo mínimo entre comprobaciones del mismo dominio.

La configuración se obtiene de:

```
settings.CERTIFICATE_CHECK_MIN_INTERVAL_SECONDS
```

El valor configurado debe respetarse tanto para las comprobaciones manuales como para las automáticas.

La automatización debe gestionar esta excepción:

```
from certificates.services import CheckRateLimitError

try:
    check = check_domain(domain)
except CheckRateLimitError as error:
    retry_after = error.retry_after_seconds
```

Condiciones:

* No debe realizarse una segunda conexión TLS si se supera el límite.  
* No debe crearse un nuevo registro `CertificateCheck` cuando la comprobación se rechaza por frecuencia.  
* El tiempo restante debe obtenerse de `retry_after_seconds`.  
* La tarea debe gestionar el reintento sin generar ejecuciones repetitivas innecesarias.  
* Una comprobación fallida por motivos de red también consume la reserva de frecuencia.

El limitador es compartido y no debe crearse otro mecanismo paralelo en `notifications`.

## **6\. Resultados de las comprobaciones**

El servicio devuelve una instancia de `CertificateCheck`.

Los estados posibles de la comprobación son:

| Estado | Significado |
| :---- | :---- |
| `success` | Comprobación correcta. |
| `connection_error` | Error de conexión. |
| `validation_error` | Error de validación TLS. |
| `check_error` | Error durante la comprobación. |

Cuando la comprobación es satisfactoria, puede consultarse el estado del certificado:

| Estado | Significado |
| :---- | :---- |
| `valid` | Certificado válido. |
| `expiring` | Próximo a caducar. |
| `expired` | Caducado. |
| `invalid` | No válido. |
| `unknown` | Desconocido. |

La automatización y las notificaciones deben distinguir entre el resultado de la comprobación y el estado del certificado.

No deben interpretar todos los errores de conexión como certificados caducados.

## **7\. Consulta de resultados persistidos**

El historial se almacena en `CertificateCheck`.

Ejemplo de consulta:

```
from certificates.models import CertificateCheck

checks = CertificateCheck.objects.filter(
    domain=domain
).order_by("-checked_at", "-id")
```

El certificado actual conocido se almacena en `Certificate` y está relacionado uno a uno con `Domain`.

La automatización debe utilizar los resultados persistidos, evitando realizar comprobaciones adicionales únicamente para preparar una notificación.

## **8\. Excepciones y errores**

La automatización debe contemplar:

* `CheckRateLimitError`: comprobación rechazada por frecuencia.  
* `ValueError`: dominio no guardado o inexistente.  
* Errores de base de datos: deben gestionarse sin ocultar fallos de persistencia.  
* Resultados con estados distintos de `success`: deben registrarse y tratarse según las reglas de automatización.

No debe asumirse que cualquier excepción equivale a un certificado inválido.

## **9\. Criterios de aceptación de la integración**

La integración automática se considerará correcta cuando:

1. Seleccione únicamente dominios activos.  
2. Utilice `check_domain()` como único servicio de comprobación.  
3. Respete el limitador compartido.  
4. No cree comprobaciones adicionales cuando se rechace una solicitud por frecuencia.  
5. Mantenga los registros históricos.  
6. No sobrescriba el último certificado válido ante una comprobación fallida.  
7. Distinga errores de conexión, validación y comprobación.  
8. Permita que las notificaciones consulten los resultados persistidos.  
9. Disponga de pruebas automatizadas para los escenarios anteriores.

## **10\. Archivos que no deben modificarse sin justificación técnica**

* `certificates/services.py`  
* `certificates/models.py`  
* `certificates/migrations/`

Cualquier modificación necesaria deberá justificarse, acompañarse de pruebas y revisarse antes de integrarse.

## **11\. Referencia del estado actual**

Al 29 de diciembre de 2026:

* El servicio TLS está implementado.  
* El historial de comprobaciones está implementado.  
* El limitador compartido está implementado.  
* La comprobación manual está integrada.  
* La aplicación `notifications` todavía no tiene implementada la lógica de notificaciones.  
* La suite ejecutada localmente ha obtenido **105 pruebas superadas**.

Este documento define el contrato de integración, no autoriza cambios directos sobre `develop`.

