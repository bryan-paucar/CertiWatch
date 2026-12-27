# **Informe de estado y continuidad del desarrollo de CertiWatch**

**Fecha:** 26 de diciembre de 2026  
**Proyecto:** CertiWatch  
**Tipo de documento:** Informe de estado e instrucciones de continuidad del desarrollo  
**Destinatarios:** Bryan, Xiomara y Fred  
**Rama de referencia:** `develop`  
**Repositorio:** `bryan-paucar/CertiWatch`  
**Estado general:** Gestión de dominios, modelos de certificados y servicio de comprobación TLS implementados, probados e integrados en `develop`.

---

## **1\. Objetivo del informe**

Este documento recoge el estado actualizado de CertiWatch después de completar e integrar la funcionalidad de gestión de dominios en el backend.

Su finalidad es dejar constancia de:

* Los avances realizados desde el informe del 24 de diciembre de 2026\.  
* Las funcionalidades implementadas e integradas.  
* Los cambios incorporados al repositorio.  
* Las pruebas y verificaciones ejecutadas.  
* El estado actual de GitHub y del entorno local.  
* Las responsabilidades de cada integrante.  
* Las dependencias de integración que continúan pendientes.  
* Las siguientes tareas que deberán abordarse.

Este informe complementa las fuentes técnicas y organizativas del proyecto. No sustituye a la definición de CertiWatch, a `technical-decisions.md`, a las normativas vigentes ni a la metodología de trabajo.

## **2\. Resumen ejecutivo**

Desde el informe anterior, fechado el 24 de diciembre de 2026, se ha completado un nuevo bloque de desarrollo correspondiente a la gestión de dominios.

Los principales avances son:

* Implementación del formulario de gestión de dominios.  
* Implementación de las vistas para registrar, listar, consultar, modificar y eliminar dominios.  
* Incorporación de búsqueda por hostname.  
* Protección de las vistas mediante autenticación.  
* Aislamiento de los dominios según el usuario propietario.  
* Validación y normalización de los datos antes de guardar.  
* Incorporación de las rutas de gestión de dominios.  
* Creación de plantillas HTML iniciales.  
* Incorporación de pruebas automatizadas para formularios y vistas.  
* Integración de la funcionalidad mediante el Pull Request \#14.  
* Actualización de la rama local `develop`.  
* Ejecución satisfactoria de todas las pruebas después de la integración.

**La gestión de dominios está implementada, probada e integrada en `develop`.**

La aplicación dispone ahora de tres bloques técnicos importantes:

1. Modelo y gestión funcional de dominios.  
2. Modelos de certificados e historial.  
3. Servicio centralizado de comprobación TLS.

Todavía es necesario completar la integración funcional entre estos componentes, la autenticación, las plantillas visuales, el dashboard y las funcionalidades de notificaciones y automatización.

## **3\. Estado de GitHub y control de versiones**

### **3.1. Implementación de la gestión de dominios**

Se trabajó en la rama:

`feature/domain-management`

La implementación incorporó los siguientes archivos:

| Archivo | Modificación |
| :---- | :---- |
| `domains/forms.py` | Formulario Django para gestionar dominios. |
| `domains/views.py` | Vistas de listado, creación, detalle, modificación y eliminación. |
| `domains/urls.py` | Rutas de gestión de dominios. |
| `domains/templates/domains/domain_list.html` | Plantilla del listado de dominios. |
| `domains/templates/domains/domain_form.html` | Plantilla de creación y edición. |
| `domains/templates/domains/domain_detail.html` | Plantilla de detalle. |
| `domains/templates/domains/domain_confirm_delete.html` | Plantilla de confirmación de eliminación. |
| `domains/tests/test_forms.py` | Pruebas automatizadas de formularios. |
| `domains/tests/test_views.py` | Pruebas automatizadas de vistas. |
| `domains/tests/__init__.py` | Inicialización del paquete de pruebas. |
| `config/urls.py` | Integración de las rutas de dominios en el proyecto. |
| `pytest.ini` | Configuración de pytest para Django. |

**Commit de trabajo:**

`284cab5`

**Mensaje:**

`feat(domains): implementar gestión de dominios`

**Pull Request:** \#14

**Título:**

`feat(domains): implementar gestión de dominios`

**Enlace:**

[https\://github.com/bryan-paucar/CertiWatch/pull/14](https://github.com/bryan-paucar/CertiWatch/pull/14)

**Estado:** Merged and closed.

**Rama de destino:** `develop`.

### **3.2. Integración en develop**

La integración se realizó mediante el Pull Request \#14.

**Commit de integración:**

`64a1639`

**Mensaje:**

`Merge pull request #14 from bryan-paucar/feature/domain-management`

La integración se completó correctamente y los cambios se incorporaron a `develop`.

### **3.3. Estado actual del repositorio local**

Después del merge se ejecutaron:

```
git switch develop
git pull origin develop
git status
git log -5 --oneline
```

Los resultados confirmaron:

* Rama actual: `develop`.  
* Sincronización con `origin/develop`.  
* Actualización mediante fast-forward.  
* Árbol de trabajo limpio.  
* Ningún cambio pendiente de commit.

**Último commit de referencia en develop:**

`64a1639`

La rama de trabajo `feature/domain-management` continúa existiendo tanto localmente como en el repositorio remoto. Su eliminación no es necesaria para considerar terminada la integración.

## **4\. Estado de implementación del backend**

### **4.1. Aplicación domains**

La aplicación `domains` dispone ahora de la implementación inicial del modelo y de la gestión funcional de dominios.

#### **4.1.1. Modelo Domain**

El modelo `Domain` ya estaba implementado e integrado en una entrega anterior.

Sus características principales son:

* Relación con el usuario mediante `settings.AUTH_USER_MODEL`.  
* Campo `hostname` con longitud máxima de 253 caracteres.  
* Validación mediante `DomainNameValidator`.  
* Campo `port` con valor predeterminado 443\.  
* Validación del rango de puertos entre 1 y 65535\.  
* Campo `is_active`.  
* Campos `created_at` y `updated_at`.  
* Restricción de unicidad por usuario, hostname y puerto.  
* Normalización del hostname a minúsculas.

Se mantiene la restricción:

`unique_domain_user_hostname_port`

No se ha recreado ni modificado el modelo durante la implementación del CRUD.

#### **4.1.2. Formularios**

Se ha incorporado `DomainForm`, basado en `ModelForm`.

El formulario permite gestionar:

* Hostname.  
* Puerto.  
* Estado de supervisión.

El usuario propietario no se expone como campo modificable del formulario.

La asignación del propietario se realiza desde el usuario autenticado de la petición.

También se ha incorporado la validación del modelo antes de guardar los datos.

#### **4.1.3. Vistas**

Se han implementado las siguientes vistas:

| Vista | Responsabilidad |
| :---- | :---- |
| `DomainListView` | Mostrar los dominios del usuario autenticado. |
| `DomainCreateView` | Registrar nuevos dominios. |
| `DomainDetailView` | Consultar los detalles de un dominio. |
| `DomainUpdateView` | Modificar un dominio propio. |
| `DomainDeleteView` | Eliminar un dominio propio. |

Se ha incorporado un mixin común para proteger las consultas y limitar el acceso a los registros del usuario autenticado.

También se ha añadido búsqueda por hostname en el listado.

#### **4.1.4. Seguridad y aislamiento de usuarios**

Las vistas utilizan `LoginRequiredMixin`.

Las consultas de objetos individuales se filtran por el usuario autenticado.

Por tanto:

* Un usuario solo puede consultar sus propios dominios.  
* Un usuario no puede modificar dominios de otros usuarios.  
* Un usuario no puede eliminar dominios de otros usuarios.  
* Los intentos de acceder a objetos ajenos devuelven HTTP 404\.  
* El propietario del dominio se determina desde la sesión autenticada y no desde los datos enviados por el formulario.

Estas reglas están cubiertas mediante pruebas automatizadas.

#### **4.1.5. Rutas**

Se ha integrado la aplicación `domains` en `config/urls.py`.

La ruta principal es:

`/dominios/`

Las rutas implementadas son:

| Ruta | Funcionalidad |
| :---- | :---- |
| `/dominios/` | Listado de dominios. |
| `/dominios/nuevo/` | Registro de un dominio. |
| `/dominios/<id>/` | Detalle de un dominio. |
| `/dominios/<id>/editar/` | Modificación de un dominio. |
| `/dominios/<id>/eliminar/` | Eliminación de un dominio. |

#### **4.1.6. Plantillas**

Se han creado cuatro plantillas HTML iniciales:

* `domain_list.html`  
* `domain_form.html`  
* `domain_detail.html`  
* `domain_confirm_delete.html`

Estas plantillas permiten renderizar las vistas y realizar las operaciones CRUD.

Su implementación es inicial y todavía debe coordinarse con la estructura visual común, la navegación y los estilos del frontend.

Los mensajes de confirmación generados por las vistas también deberán integrarse en la estructura visual común.

### **4.2. Aplicación certificates**

La aplicación `certificates` mantiene la implementación integrada en la entrega anterior.

#### **Modelo Certificate**

Representa el certificado actual conocido para un dominio.

Contiene información como:

* Nombre común.  
* Emisor.  
* Fecha de inicio de validez.  
* Fecha de caducidad.  
* Huella SHA-256.  
* Estado del certificado.  
* Fecha de última actualización.

La relación con `Domain` es uno a uno.

#### **Modelo CertificateCheck**

Conserva el historial de comprobaciones.

Cada intento genera un registro independiente, incluso cuando se produce un error.

Permite conservar:

* Dominio comprobado.  
* Fecha y hora del intento.  
* Resultado de la comprobación.  
* Estado del certificado detectado.  
* Datos obtenidos del certificado.  
* Mensaje de error cuando corresponda.

Los errores no deben sobrescribir la última información válida conocida del certificado.

### **4.3. Servicio de comprobación TLS**

Se mantiene implementado el servicio centralizado:

`certificates/services.py`

Función principal:

`check_domain(domain: Domain) -> CertificateCheck`

El servicio realiza las siguientes operaciones:

* Validación del dominio.  
* Validación del puerto autorizado.  
* Resolución DNS.  
* Validación de las direcciones IP obtenidas.  
* Bloqueo de direcciones no permitidas.  
* Conexión a una dirección previamente validada.  
* Uso del hostname original para SNI y validación TLS.  
* Obtención de la información del certificado.  
* Cálculo de la huella SHA-256.  
* Clasificación del estado del certificado.  
* Registro del resultado en el historial.  
* Actualización del certificado actual cuando corresponde.  
* Protección frente a resultados concurrentes obsoletos.

La comprobación TLS está implementada y probada a nivel de servicio.

**Todavía queda pendiente su integración funcional con las vistas y la interfaz de usuario.**

### **4.4. Restricciones de seguridad**

Se mantienen las decisiones de seguridad establecidas en `technical-decisions.md`.

En particular:

* El puerto inicialmente autorizado para comprobaciones TLS es el 443\.  
* El modelo `Domain` puede almacenar puertos entre 1 y 65535, pero esto no significa que todos estén autorizados para comprobaciones.  
* Se deben bloquear direcciones IP privadas y destinos no permitidos.  
* Se debe prevenir SSRF y DNS rebinding.  
* Las comprobaciones manuales y automáticas deben utilizar el mismo servicio centralizado.  
* Debe mantenerse la limitación de solicitudes de comprobación.

No se deben ampliar los puertos autorizados ni modificar los controles de seguridad sin una decisión técnica documentada.

## **5\. Pruebas y verificaciones realizadas**

### **5.1. Pruebas de gestión de dominios**

Se ejecutó:

```
python -m pytest domains -v
```

Resultado:

* 41 pruebas superadas.  
* 4 subpruebas superadas.  
* Ningún fallo.

Se verificaron:

* Comportamiento del modelo.  
* Validación de formularios.  
* Normalización de hostname.  
* Detección de duplicados.  
* Aislamiento entre usuarios.  
* Acceso a las vistas.  
* Operaciones CRUD.  
* Redirecciones de usuarios no autenticados.  
* Renderizado de las cinco vistas.

### **5.2. Pruebas globales antes de la integración**

Se ejecutó:

```
python -m pytest -v
```

Resultado:

* 80 pruebas superadas.  
* 57 subpruebas superadas.  
* Ningún fallo.

### **5.3. Pruebas globales después de la integración**

Una vez actualizado `develop`, se volvió a ejecutar:

```
python -m pytest -v
```

**Resultado final:**

`80 passed, 57 subtests passed in 12.04s`

Esto confirma que la implementación de gestión de dominios se integró sin introducir fallos en las pruebas automatizadas existentes.

### **5.4. Comprobaciones de Git**

Antes del commit se ejecutó:

```
git diff --cached --check
```

No se detectaron errores de formato.

La preparación del commit incluyó 12 archivos, con:

* 531 inserciones.  
* 3 eliminaciones.

Después del merge se confirmó que el árbol de trabajo estaba limpio.

Las pruebas y comprobaciones descritas corresponden al entorno local de Bryan. No deben interpretarse como una validación completa de todas las funcionalidades de la aplicación.

## **6\. Arquitectura y distribución de responsabilidades**

Se mantiene la arquitectura monolítica basada en Django.

Las aplicaciones principales son:

| Aplicación | Responsabilidad |
| :---- | :---- |
| `accounts` | Usuarios y autenticación. |
| `domains` | Registro y gestión de dominios. |
| `certificates` | Comprobaciones TLS, certificados e historial. |
| `notifications` | Alertas, correos electrónicos y automatización. |

La distribución de trabajo continúa siendo la siguiente.

### **6.1. Bryan — Backend y gestión de certificados**

Responsabilidades:

* Gestión de dominios.  
* Comprobaciones TLS.  
* Obtención y procesamiento de certificados.  
* Historial de comprobaciones.  
* Lógica de negocio del backend.  
* Pruebas automatizadas del backend.  
* Integración técnica entre dominios y certificados.

**Estado actual:** la gestión CRUD de dominios y el servicio TLS están implementados e integrados. La siguiente fase consiste en completar la integración funcional de las comprobaciones manuales y coordinar las dependencias con el resto de aplicaciones.

### **6.2. Xiomara — Frontend, usuarios e interfaz**

Responsabilidades:

* Diseño de la interfaz mediante HTML, CSS y Bootstrap.  
* Estructura común de plantillas.  
* Navegación.  
* Formularios.  
* Registro e inicio de sesión.  
* Dashboard.  
* Integración visual de dominios y certificados.  
* Pruebas JavaScript con Vitest.

**Dependencias actuales:** la aplicación de dominios ya dispone de rutas, vistas y plantillas iniciales. La integración visual deberá utilizar estas vistas y respetar sus contratos de datos y permisos.

También deberá coordinarse la ruta de autenticación utilizada por las vistas protegidas.

### **6.3. Fred — Notificaciones y automatización**

Responsabilidades:

* Servicio de envío de correos electrónicos.  
* Configuración SMTP.  
* Sistema de alertas de caducidad.  
* Modelo y preferencias de notificación.  
* Automatización de comprobaciones.  
* Prevención de notificaciones duplicadas.  
* Pruebas del módulo.  
* Apoyo en pruebas E2E y despliegue.

Los umbrales de notificación establecidos son:

* 30 días antes de la caducidad.  
* 15 días antes de la caducidad.  
* 7 días antes de la caducidad.  
* Cuando el certificado haya caducado.

El estado concreto de las implementaciones de Fred deberá verificarse con sus respectivas entregas antes de considerar terminadas estas funcionalidades.

## **7\. Funcionalidades pendientes**

### **7.1. Integración de autenticación**

Las vistas de dominios utilizan `LoginRequiredMixin`.

La redirección de usuarios no autenticados se realiza hacia:

`/accounts/login/`

Debe coordinarse con la implementación de autenticación para garantizar que esta ruta resuelva al formulario de inicio de sesión real.

También deberán integrarse correctamente:

* Registro.  
* Inicio de sesión.  
* Cierre de sesión.  
* Protección de páginas privadas.  
* Mensajes de sesión.  
* Navegación según el estado de autenticación.

Esta parte corresponde principalmente al área de Xiomara.

### **7.2. Integración visual del frontend**

Las plantillas iniciales de dominios deberán integrarse con:

* Plantilla base común.  
* Navegación principal.  
* Bootstrap.  
* Estilos generales.  
* Mensajes de éxito y error.  
* Formularios visuales.  
* Diseño adaptable.

No se debe duplicar la lógica de negocio en el frontend.

Las operaciones deberán seguir utilizando las vistas y formularios Django implementados en el backend.

### **7.3. Integración de comprobaciones manuales TLS**

Esta es la siguiente tarea principal del área de Bryan.

El objetivo será permitir que un usuario autenticado pueda solicitar una comprobación TLS desde la aplicación.

La integración deberá:

1. Identificar el dominio solicitado.  
2. Verificar que pertenece al usuario autenticado.  
3. Aplicar las restricciones de seguridad correspondientes.  
4. Utilizar el servicio centralizado `check_domain()`.  
5. Registrar el resultado en `CertificateCheck`.  
6. Actualizar el certificado actual cuando corresponda.  
7. Mostrar el resultado de forma comprensible.  
8. Permitir consultar el historial.

La integración deberá coordinarse con la autenticación y con el mecanismo compartido de limitación de frecuencia.

No se debe implementar una segunda lógica de conexión TLS dentro de las vistas.

Las comprobaciones manuales y automáticas deberán reutilizar el servicio centralizado.

### **7.4. Dashboard**

Continúa pendiente la implementación e integración del dashboard.

Deberá permitir consultar:

* Número total de dominios.  
* Certificados válidos.  
* Certificados próximos a caducar.  
* Certificados caducados.  
* Comprobaciones con errores.  
* Próximos vencimientos.  
* Últimas comprobaciones.

La información deberá proceder de los modelos existentes y respetar el aislamiento por usuario.

### **7.5. Notificaciones y automatización**

Continúa pendiente completar e integrar:

* Configuración SMTP.  
* Servicio de envío de correos.  
* Modelos de notificación.  
* Preferencias de usuario.  
* Umbrales de caducidad.  
* Prevención de duplicados.  
* Automatización de comprobaciones.  
* Automatización de avisos.  
* Registro de notificaciones enviadas.

La implementación deberá respetar las decisiones de `technical-decisions.md`.

### **7.6. Pruebas de integración y End-to-End**

Aunque las pruebas unitarias y de servicio actuales son satisfactorias, todavía es necesario ampliar la verificación global.

Se deberán incorporar progresivamente:

* Pruebas de integración entre aplicaciones.  
* Pruebas de autenticación y permisos.  
* Pruebas de integración entre dominios y certificados.  
* Pruebas de comprobaciones manuales desde las vistas.  
* Pruebas de notificaciones.  
* Pruebas de automatización.  
* Pruebas JavaScript con Vitest.  
* Pruebas End-to-End con Playwright.

## **8\. Criterios para continuar el desarrollo**

Se mantienen las reglas establecidas en la documentación vigente:

* Trabajar siempre desde `develop` actualizado.  
* Crear una rama específica para cada funcionalidad.  
* No desarrollar directamente sobre `main` ni `develop`.  
* Consultar las instrucciones de Copilot antes de modificar código.  
* Respetar los modelos y contratos técnicos existentes.  
* No recrear funcionalidades que ya están implementadas.  
* No introducir cambios de arquitectura sin una decisión técnica previa.  
* Utilizar GitHub Copilot para implementar las modificaciones indicadas.  
* Revisar el código antes de integrarlo.  
* Ejecutar las pruebas correspondientes.  
* Utilizar Conventional Commits.  
* Integrar mediante Pull Requests.  
* Mantener la documentación alineada con el código.

La dirección técnica continúa centralizada en ChatGPT.

GitHub Copilot se utilizará como herramienta de implementación y los integrantes ejecutarán las tareas correspondientes a sus responsabilidades.

## **9\. Punto exacto de continuidad**

El estado de referencia para retomar el desarrollo es el siguiente:

**Repositorio:** `bryan-paucar/CertiWatch`

**Rama de referencia:** `develop`

**Último commit integrado:**

`64a1639`

**Último commit funcional de Bryan:**

`284cab5`

**Pull Request más reciente de Bryan:** \#14

**Estado del Pull Request:** Merged and closed.

**Estado de Git local:** sincronizado con `origin/develop`, sin cambios pendientes.

**Último resultado global de pruebas:**

`80 passed, 57 subtests passed in 12.04s`

### **9.1. Entregas integradas**

| Entrega | Referencia | Estado |
| :---- | :---- | :---- |
| Configuración inicial y modelo Domain | Entregas anteriores | Integrada. |
| Modelos de certificados y servicio TLS | Pull Request \#12 | Integrada. |
| Gestión de dominios CRUD | Pull Request \#14 | Integrada. |

### **9.2. Siguiente tarea de Bryan**

La siguiente tarea principal de Bryan será:

**Integrar la comprobación manual de certificados TLS desde la aplicación Django.**

Antes de comenzar:

1. Confirmar que `develop` sigue sincronizada con GitHub.  
2. Revisar las instrucciones de Copilot.  
3. Consultar `certificates/services.py`.  
4. Revisar las vistas y rutas existentes de `domains`.  
5. Revisar las decisiones de seguridad y limitación de frecuencia.  
6. Coordinar las dependencias con autenticación.  
7. Crear una rama específica para la integración de comprobaciones manuales.

No se debe rehacer el servicio TLS ni crear una segunda implementación de las conexiones.

### **9.3. Dependencias que deben coordinarse**

Antes de completar la integración funcional deberán estar coordinados:

* La autenticación y las rutas de acceso.  
* La asociación entre usuario y dominio.  
* La limitación de solicitudes de comprobación.  
* La integración de los resultados en las vistas.  
* La presentación de la información en las plantillas.

Estas dependencias deberán resolverse sin duplicar responsabilidades entre aplicaciones.

## **10\. Conclusión**

Durante esta etapa, CertiWatch ha avanzado desde disponer de los modelos iniciales de dominio y certificados hasta contar con una gestión funcional de dominios y un servicio de comprobación TLS con almacenamiento del certificado actual e historial.

La gestión de dominios se ha implementado, probado e integrado mediante el Pull Request \#14.

La rama `develop` se encuentra actualizada y las 80 pruebas y 57 subpruebas han vuelto a superarse después de la integración.

El proyecto dispone de una base backend más completa para continuar con la integración funcional de las comprobaciones manuales, la autenticación y la interfaz.

**La siguiente prioridad del desarrollo será conectar la gestión de dominios con el servicio de comprobación TLS desde la aplicación, coordinando las dependencias de autenticación, seguridad y limitación de frecuencia.**

Este informe representa el estado conocido de CertiWatch a fecha de 26 de diciembre de 2026\. Cualquier avance posterior deberá incorporarse a una nueva actualización de continuidad.

---

**Fin del documento.**

&nbsp;