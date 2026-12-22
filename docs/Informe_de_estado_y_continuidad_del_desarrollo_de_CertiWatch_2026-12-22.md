# **Informe de estado y continuidad del desarrollo de CertiWatch**

**Fecha:** 22 de diciembre de 2026  
**Proyecto:** CertiWatch  
**Tipo de documento:** Estado del proyecto e instrucciones de continuidad  
**Destinatarios:** Bryan, Xiomara y Fred  
**Rama de referencia:** `develop`  
**Estado general:** Documentación actualizada e implementación inicial del modelo Domain integrada y verificada.

---

## **1\. Objetivo del informe**

Este documento recoge el estado actualizado de CertiWatch después de completar dos bloques de trabajo:

1. Actualización e integración de la documentación técnica y normativa definitiva.  
2. Implementación, pruebas e integración del modelo `Domain`.

Su finalidad es permitir que cualquier integrante del equipo pueda retomar el desarrollo conociendo qué se ha realizado, qué está integrado, qué se ha comprobado y qué tareas siguen pendientes.

Este informe complementa las fuentes técnicas y organizativas del proyecto. No sustituye a `technical-decisions.md`, a la definición del proyecto ni a las normativas vigentes.

## **2\. Resumen ejecutivo**

Desde el informe anterior, fechado el 21 de diciembre de 2026 a las 15:56, se han completado los siguientes avances:

* Actualización de cuatro documentos definitivos del repositorio.  
* Integración de la actualización documental en `develop`.  
* Implementación del modelo Django `Domain`.  
* Creación de su migración inicial.  
* Incorporación de nueve pruebas automatizadas.  
* Ejecución satisfactoria de las pruebas.  
* Integración de `feature/domain-model` en `develop`.  
* Verificación de Django y de las pruebas después de la integración.  
* Eliminación de las ramas temporales ya integradas.

El resultado es una rama `develop` actualizada, limpia y con las dos entregas incorporadas.

Todavía no está implementada la funcionalidad completa de gestión de dominios ni el servicio de comprobación TLS/SSL.

## **3\. Estado de GitHub y control de versiones**

### **3.1. Integración de la documentación**

Se creó la rama:

`docs/update-project-documentation`

Se actualizaron los siguientes cuatro archivos:

| Archivo | Cambio |
| :---- | :---- |
| `.github/copilot-instructions.md` | Sustituido por la versión definitiva combinada. |
| `docs/technical-decisions.md` | Actualizado con la versión definitiva. |
| `docs/Normativa_de_idioma_y_comunicacion_CertiWatch_2026-12-21.md` | Actualizada. |
| `docs/Normativa_de_uso_de_GitHub_Copilot_y_Copilot_Spaces_CertiWatch_2026-12-21.md` | Actualizada. |

**Commit de trabajo:** `041fdd6`

**Mensaje:**

`docs: actualizar documentación técnica y normativa`

La rama se publicó en GitHub y se integró mediante un Pull Request hacia `develop`.

**Commit de integración en develop:** `e446208`

Una vez confirmada la integración, se eliminó la rama documental tanto localmente como en GitHub.

### **3.2. Integración del modelo Domain**

Se trabajó en la rama:

`feature/domain-model`

Se incorporaron los siguientes archivos:

| Archivo | Contenido |
| :---- | :---- |
| `domains/models.py` | Modelo Django `Domain`. |
| `domains/migrations/0001_initial.py` | Migración inicial del modelo. |
| `domains/test_models.py` | Nueve pruebas automatizadas. |

El archivo `domains/tests.py` existente se mantuvo sin modificaciones.

**Commit de trabajo:** `e36704b`

**Mensaje:**

`feat(domains): añadir modelo de dominios y sus pruebas`

La integración se realizó mediante el Pull Request **\#6**, dirigido a `develop`.

**Commit de integración en develop:** `2f6d300`

El Pull Request se fusionó correctamente y se eliminó la rama `feature/domain-model` tanto localmente como en GitHub.

### **3.3. Estado actual de las ramas**

La situación confirmada mediante `git branch -a` después de la limpieza es:

| Rama | Estado |
| :---- | :---- |
| `main` | Conservada. |
| `develop` | Rama activa, actualizada y sincronizada. |
| `origin/develop` | Conservada y sincronizada con la rama local. |
| `origin/feature/notification-email-service` | Conservada. Corresponde al trabajo de Fred. |
| `feature/domain-model` | Eliminada después de su integración. |
| `docs/update-project-documentation` | Eliminada después de su integración. |

No se debe eliminar ni modificar la rama de Fred.

### **3.4. Estado del repositorio local**

Última comprobación:

```
On branch develop
Your branch is up to date with 'origin/develop'.

nothing to commit, working tree clean
```

Por tanto:

* La rama local `develop` está sincronizada con GitHub.  
* No hay cambios locales pendientes.  
* Los dos bloques de trabajo están integrados.  
* No es necesario realizar otro commit ni push para estas entregas.

## **4\. Documentación vigente**

La documentación definitiva ya está incorporada en `develop`.

Los documentos actualizados son:

* `docs/technical-decisions.md`  
* `docs/Normativa_de_idioma_y_comunicacion_CertiWatch_2026-12-21.md`  
* `docs/Normativa_de_uso_de_GitHub_Copilot_y_Copilot_Spaces_CertiWatch_2026-12-21.md`  
* `.github/copilot-instructions.md`

Se mantienen como fuentes complementarias los documentos de definición del proyecto, distribución del trabajo, criterios de dirección técnica, cronograma y preferencias de redacción.

Las instrucciones de Copilot deben consultarse antes de solicitar modificaciones de código mediante el asistente de programación.

## **5\. Entorno de desarrollo verificado**

El entorno de Bryan, en Windows, se ha utilizado satisfactoriamente durante esta fase.

| Elemento | Versión o estado |
| :---- | :---- |
| Sistema operativo | Windows |
| Python | 3.14.7 |
| Django | 6.1.4 |
| pytest | 9.2.0 |
| pytest-django | 4.14.0 |
| PostgreSQL | 19 |
| Entorno virtual | `.venv` |
| Editor | PyCharm |
| Repositorio local | `D:\Proyectos\CertiWatch` |

El intérprete utilizado en las pruebas fue:

`D:\Proyectos\CertiWatch\.venv\Scripts\python.exe`

El archivo `.env` permanece en el entorno local y excluido de Git. No debe incorporarse al repositorio ni compartirse su contenido.

## **6\. Implementación del modelo Domain**

### **6.1. Funcionalidad implementada**

Se ha incorporado el modelo `Domain`, que representa un dominio supervisado por un usuario.

Sus características son:

* Relación con el usuario mediante `settings.AUTH_USER_MODEL`.  
* Campo `hostname` con longitud máxima de 253 caracteres.  
* Validación mediante `DomainNameValidator`.  
* Campo `port` de tipo `PositiveIntegerField`.  
* Puerto predeterminado 443\.  
* Validadores de puerto entre 1 y 65535\.  
* Campo `is_active`, activo por defecto.  
* Campos `created_at` y `updated_at`.  
* Restricción de unicidad por combinación de usuario, hostname y puerto.  
* Normalización del hostname a minúsculas antes de guardar.  
* Representación textual mediante hostname y puerto.

La restricción de unicidad está definida en la base de datos mediante:

`unique_domain_user_hostname_port`

### **6.2. Criterios técnicos que deben respetarse**

El modelo permite almacenar puertos dentro del rango de 1 a 65535\.

Sin embargo, la primera implementación del servicio de comprobación TLS deberá aplicar la restricción de seguridad establecida para utilizar inicialmente el puerto 443\.

La validación de los datos deberá realizarse expresamente antes de guardar cuando corresponda. El método `save()` del modelo normaliza el hostname, pero no ejecuta automáticamente `full_clean()`.

También debe tenerse en cuenta que las operaciones masivas que evitan el método `save()` pueden omitir esa normalización.

Estos aspectos deberán considerarse al implementar los formularios, vistas y servicios.

## **7\. Pruebas y verificaciones realizadas**

### **7.1. Pruebas automatizadas de Domain**

Se ejecutó:

```
python -m pytest --ds=config.settings domains/test_models.py -v
```

Resultado:

```
9 passed, 4 subtests passed
```

Tiempo de ejecución en la primera comprobación: 1,23 segundos.

Después de integrar el modelo en `develop`, se volvió a ejecutar el mismo conjunto de pruebas.

Resultado:

```
9 passed, 4 subtests passed
```

Tiempo de ejecución: 0,75 segundos.

Las pruebas verifican:

1. Puerto y estado activo predeterminados.  
2. Normalización del hostname a minúsculas.  
3. Rechazo de hostname inválido.  
4. Aceptación de los límites válidos del puerto.  
5. Rechazo de puertos fuera del rango.  
6. Restricción de duplicados en la base de datos.  
7. Prevención de duplicados por diferencias entre mayúsculas y minúsculas.  
8. Permiso para registrar el mismo dominio y puerto para usuarios diferentes.  
9. Representación textual del objeto.

### **7.2. Comprobaciones de Django**

Se ejecutó:

```
python manage.py check
```

Resultado:

```
System check identified no issues (0 silenced).
```

También se comprobó:

```
python manage.py makemigrations --check --dry-run
```

Resultado:

```
No changes detected
```

Y:

```
python manage.py showmigrations domains
```

Resultado observado:

```
domains
 [X] 0001_initial
```

La migración inicial de Domain figura como aplicada en la base de datos configurada en el entorno de Bryan.

### **7.3. Alcance de las pruebas**

Las pruebas anteriores validan el modelo `Domain` y sus restricciones.

No deben interpretarse como una validación de toda la aplicación.

Todavía no se han acreditado mediante esta fase:

* Pruebas del servicio TLS.  
* Pruebas de seguridad SSRF.  
* Pruebas de integración entre aplicaciones.  
* Pruebas de vistas y formularios.  
* Pruebas E2E.  
* Pruebas de envío de correo.  
* Pruebas de automatización periódica.

## **8\. Arquitectura y responsabilidades del proyecto**

Se mantiene la arquitectura monolítica basada en Django y las cuatro aplicaciones establecidas:

| Aplicación | Responsabilidad |
| :---- | :---- |
| `accounts` | Usuarios y autenticación. |
| `domains` | Registro y gestión de dominios. |
| `certificates` | Comprobaciones TLS, certificados e historial. |
| `notifications` | Alertas, correos electrónicos y automatización. |

La distribución del trabajo sigue siendo:

| Integrante | Responsabilidades |
| :---- | :---- |
| Bryan | Gestión de dominios, backend relacionado, comprobaciones TLS, certificados e historial. |
| Xiomara | Frontend, usuarios, autenticación, dashboard, formularios y pruebas JavaScript. |
| Fred | Notificaciones, correo electrónico, automatizaciones, prevención de duplicados y apoyo en pruebas E2E y despliegue. |

La integración de Domain no modifica esta distribución.

Los cambios que afecten a varios módulos deberán coordinarse antes de implementarse.

## **9\. Funcionalidades pendientes**

La implementación actual es una base inicial. Las siguientes tareas continúan pendientes.

### **9.1. Responsabilidad de Bryan**

**Prioridad: desarrollar el servicio de comprobación TLS/SSL.**

Tareas:

1. Revisar el diseño de los modelos `Certificate` y `CertificateCheck`.  
2. Implementar el servicio encargado de establecer conexiones TLS.  
3. Obtener y analizar la información del certificado.  
4. Validar hostname y cadena de confianza.  
5. Calcular las fechas de emisión y caducidad.  
6. Clasificar el estado del certificado.  
7. Registrar cada intento en el historial.  
8. Diferenciar errores de conexión, validación y comprobación.  
9. Incorporar controles de seguridad frente a SSRF y DNS rebinding.  
10. Crear pruebas automatizadas del servicio.

La protección SSRF deberá contemplar:

* Validación del hostname.  
* Restricción inicial al puerto 443\.  
* Resolución de direcciones IPv4 e IPv6.  
* Bloqueo de direcciones privadas, loopback, link-local, multicast, reservadas y no especificadas.  
* Prevención de DNS rebinding.  
* Conexión a la IP previamente validada conservando el hostname original para SNI y validación TLS.  
* Timeouts y limitación de frecuencia de las comprobaciones.

No se debe implementar una conexión TLS sin incorporar estas medidas.

### **9.2. Responsabilidad de Xiomara**

Tareas pendientes de frontend y autenticación:

* Estructura común de plantillas.  
* Navegación.  
* Formularios.  
* Registro e inicio de sesión.  
* Dashboard.  
* Vistas y componentes de gestión de dominios.  
* Integración visual con los datos del backend.  
* Pruebas JavaScript con Vitest.

La interfaz deberá respetar los contratos de datos y permisos establecidos en el backend.

### **9.3. Responsabilidad de Fred**

Tareas pendientes:

* Servicio de envío de notificaciones por correo electrónico.  
* Configuración de SMTP.  
* Modelo y preferencias de notificación.  
* Aplicación de los umbrales de 30, 15, 7 y 0 días.  
* Prevención de avisos duplicados.  
* Automatización de las comprobaciones y notificaciones.  
* Pruebas del módulo.  
* Apoyo en pruebas E2E y despliegue.

La rama remota `feature/notification-email-service` debe conservarse. Su estado de integración deberá comprobarse cuando se coordine el siguiente trabajo con Fred.

## **10\. Criterios para continuar el desarrollo**

Se mantienen las siguientes reglas:

1. Trabajar desde ramas específicas para cada tarea.  
2. No realizar desarrollos directamente en `main` ni en `develop`.  
3. Crear las ramas de trabajo desde la versión actualizada de `develop`.  
4. Utilizar Conventional Commits.  
5. Revisar el código generado por GitHub Copilot.  
6. Ejecutar las pruebas pertinentes antes de solicitar la integración.  
7. Integrar mediante Pull Requests.  
8. Comprobar el resultado después de cada fusión.  
9. Eliminar las ramas temporales una vez integradas y verificadas.  
10. No modificar las ramas de otros integrantes sin coordinación.

Antes de implementar una funcionalidad, deben consultarse las instrucciones de `.github/copilot-instructions.md` y las decisiones técnicas vigentes.

## **11\. Punto exacto de continuidad**

El estado de referencia para retomar el desarrollo es el siguiente:

**Rama activa:** `develop`

**Estado Git:** sincronizada con `origin/develop`, sin cambios pendientes.

**Últimas integraciones:**

| Entrega | Commit de integración |
| :---- | :---- |
| Actualización documental | `e446208` |
| Modelo Domain | `2f6d300` |

**Último commit de trabajo del modelo Domain:** `e36704b`.

**Último commit de trabajo documental:** `041fdd6`.

### **Primera tarea recomendada para la siguiente sesión**

Continuar con el trabajo de Bryan sobre certificados, comenzando por revisar el diseño ya documentado de `Certificate` y `CertificateCheck` y definir el contrato técnico del servicio de comprobación TLS.

No se debe volver a implementar el modelo `Domain`, porque ya está integrado y probado.

Antes de iniciar la nueva tarea:

1. Confirmar que se trabaja desde `develop`.  
2. Comprobar que está sincronizada con GitHub.  
3. Revisar las instrucciones de Copilot.  
4. Consultar el diseño de los modelos y las reglas de seguridad.  
5. Crear una rama específica para la nueva funcionalidad.

---

## **12\. Conclusión**

CertiWatch ha avanzado desde una configuración inicial de Django hasta disponer de documentación técnica y normativa consolidada y de su primer modelo funcional de gestión de dominios.

Las dos entregas han sido integradas mediante Pull Requests independientes y verificadas desde `develop`.

La base de trabajo está limpia y sincronizada. La siguiente etapa consiste en desarrollar las funcionalidades principales de supervisión de certificados, manteniendo la arquitectura, las responsabilidades y los criterios de seguridad establecidos.

**Este informe representa el estado del proyecto a fecha de 22 de diciembre de 2026\. Cualquier avance posterior deberá incorporarse a una nueva actualización de continuidad.**

&nbsp;