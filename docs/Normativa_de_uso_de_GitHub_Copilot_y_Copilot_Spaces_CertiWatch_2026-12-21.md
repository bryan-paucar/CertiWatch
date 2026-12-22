# **Normativa y procedimiento de uso de GitHub Copilot y Copilot Spaces en CertiWatch**

**Proyecto:** CertiWatch
**Fecha:** 21 de diciembre de 2026
**Tipo de documento:** Normativa técnica y procedimiento de trabajo con herramientas de inteligencia artificial
**Ámbito de aplicación:** Bryan Paucar, Xiomara Valenzuela y Fred Ruíz
**Estado:** Procedimiento establecido para el equipo

---

## **1\. Objetivo**

Este documento establece cómo deberán utilizar Bryan, Xiomara y Fred GitHub Copilot y Copilot Spaces durante el desarrollo de CertiWatch.

Su finalidad es:

* Compartir el contexto técnico y funcional del proyecto.
* Conseguir que los tres integrantes trabajen con criterios comunes.
* Evitar que Copilot proponga soluciones contrarias a las decisiones técnicas aprobadas.
* Facilitar el uso de inteligencia artificial desde los respectivos entornos de desarrollo.
* Mantener la documentación y las instrucciones sincronizadas.
* Establecer un procedimiento común para consultar, generar, revisar y probar código mediante IA.

Este documento complementa las siguientes fuentes:

* `CERTIWATCH_DEFINICION_PROYECTO.md`
* `technical-decisions.md`
* `Distribución_trabajo_CertiWatch.md`
* `Criterios_de_direccion_tecnica_y_gestion_del_desarrollo_CertiWatch_2026-12-21.md`
* `Normativa_de_idioma_y_comunicacion_CertiWatch_2026-12-21.md`

No sustituye ninguna decisión técnica anterior.

## **2\. Herramientas y funciones**

CertiWatch utilizará GitHub Copilot y Copilot Spaces como herramientas complementarias.

### **2.1. GitHub Copilot**

GitHub Copilot será el asistente de programación utilizado por los integrantes desde sus respectivos entornos de desarrollo.

Sus funciones principales serán:

* Autocompletar código.
* Proponer implementaciones.
* Explicar código existente.
* Generar pruebas automatizadas.
* Ayudar a detectar errores.
* Proponer refactorizaciones.
* Analizar archivos y estructuras del proyecto.
* Ayudar a comprender dependencias y relaciones entre módulos.

Cada integrante utilizará su propia cuenta de GitHub y su propio acceso a Copilot.

No se compartirán cuentas ni credenciales.

### **2.2. GitHub Copilot Chat**

Copilot Chat permitirá mantener conversaciones sobre el código y solicitar explicaciones, propuestas o modificaciones.

Se utilizará desde el IDE de cada integrante.

El chat podrá consultar el contexto disponible en el espacio de trabajo, según las capacidades de la integración, el modo de funcionamiento y los archivos que se le proporcionen.

No deberá suponerse que Copilot puede acceder automáticamente a todos los documentos del Copilot Space.

### **2.3. GitHub Copilot Spaces**

Se utilizará un espacio compartido denominado:

`CertiWatch`

Su finalidad será centralizar el contexto del proyecto que necesita GitHub Copilot.

El espacio contendrá:

* El repositorio GitHub de CertiWatch.
* La definición del proyecto.
* Las decisiones técnicas.
* La distribución del trabajo.
* Los criterios de dirección técnica.
* El enunciado académico.
* El cronograma.
* Los informes de continuidad.
* Las normas de idioma y comunicación.
* Las preferencias de documentación.

El Space servirá como fuente de consulta compartida para los tres integrantes.

### **2.4. Repositorio GitHub**

El repositorio será el lugar donde se conservarán el código y la documentación oficial versionada.

Las instrucciones compartidas de Copilot estarán almacenadas en:

`.github/copilot-instructions.md`

La documentación técnica estará almacenada en:

`docs/`

Estos archivos serán accesibles para los tres integrantes cuando actualicen sus repositorios locales.

## **3\. Organización del Copilot Space de CertiWatch**

### **3.1. Identificación**

Nombre del espacio:

`CertiWatch`

Descripción:

Espacio compartido de desarrollo del proyecto CertiWatch. Aplicación web Django para gestionar dominios, supervisar certificados TLS/SSL y enviar notificaciones por correo electrónico sobre su caducidad. Centraliza la arquitectura, las decisiones técnicas, la documentación y los criterios de desarrollo para que Bryan, Xiomara y Fred trabajen de forma coordinada.

### **3.2. Permisos establecidos**

La configuración de acceso será:

| Integrante | Cuenta GitHub | Permiso |
| :---- | :---- | :---- |
| Bryan | `bryan-paucar` | Admin |
| Fred | `frg-skhd` | Editor |
| Xiomara | `valenzuelaxiomara1-dot` | Editor |

El acceso general permanecerá en modo:

`Restricted`

Solo las personas autorizadas podrán acceder al espacio.

Los permisos del Copilot Space y los permisos del repositorio GitHub son independientes.

Por tanto, cada integrante deberá disponer también de acceso al repositorio para consultar y modificar el código.

### **3.3. Fuentes incorporadas**

El espacio contiene las siguientes fuentes:

1. Repositorio `bryan-paucar/CertiWatch`.
2. `CERTIWATCH_DEFINICION_PROYECTO.md`.
3. `Criterios_de_direccion_tecnica_y_gestion_del_desarrollo_CertiWatch_2026-12-21.md`.
4. `Cronograma_de_reuniones_CertiWatch_2026-12-21.md`.
5. `Distribución_trabajo_CertiWatch.md`.
6. `Informe de estado y continuidad del desarrollo de CertiWatch_2026-12-21_15h-56min.md`.
7. `Normativa_de_idioma_y_comunicacion_CertiWatch_2026-12-21.md`.
8. `Preferencias_de_redaccion_de_informes_para_las_fuentes_del_proyecto_2026-12-21.md`.
9. `technical-decisions.md`.
10. `Enunciado proyecto.md`.

Las fuentes deberán mantenerse actualizadas cuando se aprueben cambios relevantes.

No se incorporarán contraseñas, claves secretas, archivos `.env` ni credenciales.

## **4\. Instrucciones generales del Copilot Space**

El apartado Instructions del espacio establece que Copilot debe:

* Actuar como asistente de programación de CertiWatch.
* Consultar las fuentes antes de proponer cambios.
* Respetar la arquitectura y las decisiones técnicas.
* No rediseñar el proyecto por iniciativa propia.
* Respetar las cuatro aplicaciones Django.
* Respetar los modelos, campos, relaciones y restricciones documentados.
* Respetar la distribución de responsabilidades.
* No introducir tecnologías o dependencias nuevas sin justificación.
* Señalar contradicciones antes de modificar código.
* Distinguir entre decisiones aprobadas, recomendaciones y tareas pendientes.
* Explicar progresivamente las soluciones.
* Mantener el español como idioma de trabajo.
* Aplicar Conventional Commits: tipos en inglés, ámbito opcional y descripción en español.

Estas instrucciones orientan el comportamiento de Copilot dentro del contexto del espacio.

La versión completa y vigente de las instrucciones se encuentra en el apartado Instructions del Copilot Space.

## **5\. Integración de las instrucciones en el repositorio**

### **5.1. Archivo compartido**

Se ha creado:

`.github/copilot-instructions.md`

Este archivo contiene las reglas que deberán orientar a GitHub Copilot cuando trabaje sobre el repositorio.

Incluye:

* Arquitectura aprobada.
* Stack tecnológico.
* Aplicaciones Django.
* Modelos y relaciones.
* Reglas funcionales.
* Medidas de seguridad.
* Distribución de responsabilidades.
* Normas de Git.
* Criterios de modificación del código.
* Estrategia de pruebas.
* Normativa de idioma.

### **5.2. Funcionamiento**

Los integrantes deberán mantener este archivo en sus copias locales mediante Git.

Las integraciones compatibles de GitHub Copilot con el IDE pueden utilizar las instrucciones del repositorio como contexto automático.

No obstante, la aplicación concreta de las instrucciones depende de la integración y de la configuración de Copilot.

El archivo no garantiza por sí solo que Copilot haya leído todos los documentos de `docs/` en cada conversación.

Por ello, cuando una tarea afecte a una decisión técnica importante, se deberá solicitar expresamente que consulte los documentos correspondientes.

### **5.3. Estructura documental**

La estructura de referencia será:

```
CertiWatch/
│
├── .github/
│   └── copilot-instructions.md
│
├── docs/
│   ├── CERTIWATCH_DEFINICION_PROYECTO.md
│   ├── technical-decisions.md
│   ├── Distribución_trabajo_CertiWatch.md
│   ├── Criterios_de_direccion_tecnica_y_gestion_del_desarrollo_CertiWatch_2026-12-21.md
│   ├── Enunciado proyecto.md
│   ├── Cronograma_de_reuniones_CertiWatch_2026-12-21.md
│   ├── Informe de estado y continuidad del desarrollo de CertiWatch_2026-12-21_15h-56min.md
│   ├── Normativa_de_idioma_y_comunicacion_CertiWatch_2026-12-21.md
│   └── Preferencias_de_redaccion_de_informes_para_las_fuentes_del_proyecto_2026-12-21.md
│
├── accounts/
├── domains/
├── certificates/
├── notifications/
├── config/
├── templates/
├── static/
└── manage.py
```

## **6\. Configuración de los entornos de desarrollo**

Cada integrante utilizará GitHub Copilot desde su propio IDE.

### **6.1. Bryan**

Entorno establecido:

* Sistema operativo: Windows.
* IDE: PyCharm.
* Repositorio local: `D:\Proyectos\CertiWatch`.
* Rama de trabajo actual: `feature/domain-model`.

GitHub Copilot está instalado y conectado a la cuenta `bryan-paucar`.

Se ha comprobado que Copilot puede consultar archivos del proyecto local y que reconoce:

* `.github/copilot-instructions.md`.
* `docs/technical-decisions.md`.
* La arquitectura de CertiWatch.
* Los campos y restricciones del modelo `Domain`.
* La normativa de idioma y las reglas de modificación del código.

### **6.2. Xiomara**

Xiomara utilizará GitHub Copilot desde su propio entorno de desarrollo.

Deberá:

1. Abrir el repositorio CertiWatch en su IDE.
2. Actualizar la rama `develop`.
3. Comprobar que existen `.github/copilot-instructions.md` y `docs/`.
4. Instalar el complemento oficial de GitHub Copilot compatible con su IDE.
5. Iniciar sesión con su propia cuenta de GitHub.
6. Abrir Copilot Chat.
7. Comprobar que Copilot puede consultar el proyecto local.
8. Utilizar las instrucciones compartidas y consultar la documentación antes de implementar funcionalidades.

### **6.3. Fred**

Fred seguirá el mismo procedimiento:

1. Abrir el repositorio CertiWatch en su IDE.
2. Actualizar la rama `develop`.
3. Comprobar que existen `.github/copilot-instructions.md` y `docs/`.
4. Instalar el complemento oficial de GitHub Copilot compatible con su IDE.
5. Iniciar sesión con su propia cuenta de GitHub.
6. Abrir Copilot Chat.
7. Comprobar que Copilot puede consultar el proyecto local.
8. Utilizar las instrucciones compartidas y consultar la documentación antes de implementar funcionalidades.

Las extensiones y los menús pueden variar según el IDE y su versión.

No se exige que los tres integrantes utilicen el mismo editor.

## **7\. Procedimiento de trabajo con Copilot Chat**

### **7.1. Iniciar una conversación**

Para comenzar una tarea:

1. Abrir el proyecto CertiWatch en el IDE.
2. Abrir GitHub Copilot Chat.
3. Iniciar una conversación nueva cuando se vaya a abordar una tarea independiente.
4. Indicar claramente el objetivo.
5. Identificar los archivos que pueden modificarse.
6. Indicar qué documentos debe consultar.
7. Establecer las limitaciones de la tarea.

### **7.2. Consulta inicial recomendada**

Al comenzar a trabajar en una funcionalidad, se recomienda utilizar una instrucción similar a esta:

```
Estamos trabajando en CertiWatch.

Antes de proponer cambios:

1. Consulta .github/copilot-instructions.md.
2. Consulta docs/technical-decisions.md.
3. Consulta la documentación específica de la tarea.
4. Identifica las decisiones técnicas que afectan a esta implementación.
5. Comprueba los archivos existentes relacionados.

Explícame qué vas a implementar y qué archivos necesitas modificar.

No modifiques nada todavía.
```

### **7.3. Solicitud de implementación**

Una vez revisada la propuesta, se podrá solicitar la implementación.

La instrucción deberá especificar:

* Funcionalidad que se quiere desarrollar.
* Aplicación Django correspondiente.
* Archivos que pueden modificarse.
* Decisiones técnicas que deben respetarse.
* Pruebas que deben realizarse.
* Resultado esperado.

Ejemplo:

```
Implementa la tarea acordada.

Respeta las decisiones documentadas y limita los cambios
a los archivos autorizados.

Antes de terminar:

- Explica los cambios realizados.
- Indica los archivos modificados.
- Señala las pruebas necesarias.
- No afirmes que funciona si no se ha comprobado.
```

### **7.4. Revisión del código generado**

Ningún integrante deberá aceptar automáticamente todo el código generado por Copilot.

Antes de integrar cambios deberá comprobar:

1. Que respeta la arquitectura.
2. Que respeta los modelos y relaciones.
3. Que no introduce dependencias innecesarias.
4. Que no modifica archivos ajenos a la tarea.
5. Que no contiene secretos.
6. Que mantiene las medidas de seguridad.
7. Que las pruebas correspondientes se ejecutan correctamente.

Los integrantes deberán comprender el código que incorporan.

## **8\. Uso del Copilot Space durante el desarrollo**

Copilot Spaces y Copilot Chat en el IDE cumplen funciones complementarias.

### **8.1. Para qué utilizar Copilot Spaces**

Se utilizará principalmente para:

* Consultar la definición global del proyecto.
* Consultar decisiones técnicas.
* Revisar la distribución de responsabilidades.
* Consultar el alcance funcional.
* Resolver dudas sobre la arquitectura.
* Mantener un contexto compartido entre integrantes.
* Incorporar documentación relevante para futuras tareas.

Ejemplos de consultas:

* ¿Qué arquitectura utiliza CertiWatch?
* ¿Qué relaciones están establecidas entre Domain y CertificateCheck?
* ¿Qué medidas anti-SSRF debemos implementar?
* ¿Qué responsabilidades corresponden a Fred?
* ¿Qué decisiones están aprobadas sobre las notificaciones?

### **8.2. Para qué utilizar Copilot Chat en el IDE**

Se utilizará principalmente para:

* Trabajar con los archivos locales.
* Comprender código existente.
* Implementar funciones.
* Modificar modelos.
* Generar formularios y vistas.
* Crear pruebas.
* Corregir errores.
* Revisar cambios concretos.

### **8.3. Diferencia importante**

El contenido del Copilot Space no debe considerarse automáticamente disponible en todas las conversaciones de Copilot Chat del IDE.

El Space centraliza fuentes e instrucciones para su consulta dentro de GitHub Copilot, pero el contexto disponible en PyCharm, Visual Studio Code u otro IDE depende de la integración utilizada.

Por tanto:

* El Copilot Space será la referencia contextual compartida.
* El repositorio será la referencia versionada del código y la documentación.
* `.github/copilot-instructions.md` proporcionará instrucciones compartidas al IDE cuando la integración las admita.
* Copilot Chat trabajará con el contexto local y los archivos que pueda consultar.

No se afirmará que un IDE está conectado al Space hasta comprobar esa integración de forma efectiva.

## **9\. Distribución de responsabilidades y uso de Copilot**

### **9.1. Bryan**

Responsabilidades principales:

* Backend.
* Gestión de dominios.
* Modelos y relaciones asignados.
* Comprobaciones TLS.
* Certificados.
* Historial de comprobaciones.
* Pruebas backend.

Uso recomendado de Copilot:

* Explicación e implementación de modelos.
* Validación de dominios.
* Servicios TLS.
* Seguridad de las conexiones.
* Pruebas de modelos y servicios.
* Depuración del backend.

### **9.2. Xiomara**

Responsabilidades principales:

* Frontend.
* Dashboard.
* Formularios.
* Navegación.
* Registro e inicio de sesión.
* Pruebas JavaScript.

Uso recomendado de Copilot:

* Creación de plantillas Django.
* Estructura HTML.
* Bootstrap y CSS.
* JavaScript.
* Formularios.
* Integración de las vistas.
* Pruebas Vitest.

Las rutas, nombres de vistas y contratos de integración deberán respetar los establecidos para el proyecto.

### **9.3. Fred**

Responsabilidades principales:

* Notificaciones.
* Correo electrónico.
* Automatización.
* Control de duplicados.
* Apoyo en pruebas E2E y despliegue.

Uso recomendado de Copilot:

* Servicios de correo.
* Plantillas de mensajes.
* Gestión de errores SMTP.
* Lógica de notificaciones.
* Prevención de duplicados.
* Automatización de comprobaciones.
* Pruebas del servicio.

La implementación deberá respetar los modelos y relaciones documentados y los contratos de integración establecidos.

## **10\. Procedimiento de sincronización**

Los tres integrantes deberán mantener sus repositorios actualizados.

Cuando se integre documentación o instrucciones nuevas en `develop`, deberán actualizar sus copias locales.

Procedimiento habitual:

```
git switch develop
git pull origin develop
```

A continuación, cada integrante deberá actualizar su rama de trabajo incorporando los cambios de `develop`, siempre que sea necesario y siguiendo el flujo de Git acordado.

Antes de empezar una tarea se comprobará:

```
git branch --show-current
git status
```

No se deberán sobrescribir cambios locales ni mezclar tareas independientes.

## **11\. Actualización del Copilot Space**

Cuando se aprueben nuevas decisiones o se modifique documentación importante:

1. Actualizar el documento correspondiente en el repositorio.
2. Revisar los cambios.
3. Integrarlos mediante Pull Request.
4. Comprobar que el Copilot Space dispone de la versión actualizada de la fuente correspondiente.
5. Actualizar o sustituir las fuentes del Space cuando sea necesario.

No se mantendrán versiones contradictorias de un mismo documento como referencias vigentes sin indicar cuál prevalece.

Los informes históricos se conservarán como antecedentes, pero no deberán utilizarse para contradecir decisiones técnicas posteriores.

## **12\. Seguridad y privacidad**

Los integrantes deberán respetar las siguientes reglas:

* No compartir contraseñas ni claves secretas con Copilot.
* No incorporar archivos `.env` al repositorio ni al Copilot Space.
* No subir credenciales SMTP ni datos de acceso a PostgreSQL.
* No incluir información personal innecesaria.
* Revisar los cambios propuestos por IA antes de ejecutarlos.
* No autorizar operaciones destructivas sin comprender sus consecuencias.
* Mantener restringido el acceso al Copilot Space.
* No compartir cuentas personales de GitHub.

## **13\. Idioma obligatorio**

Se aplicará la normativa:

`docs/Normativa_de_idioma_y_comunicacion_CertiWatch_2026-12-21.md`

El español será el idioma obligatorio para:

* Conversaciones de trabajo.
* Prompts de Copilot.
* Documentación.
* Descripciones de commits.
* Pull Requests.
* Comentarios de revisión.
* Textos de interfaz.
* Mensajes y correos electrónicos.

### **13.1. Convención de commits**

Los mensajes de commit seguirán obligatoriamente Conventional Commits.

Formato:

`tipo(ámbito): descripción del cambio`

Se aplicarán las siguientes reglas:

* Los tipos se escribirán en inglés: `feat`, `fix`, `test`, `docs`, `refactor`, `style`, `perf`, `build`, `ci` y `chore`.
* El ámbito será opcional y podrá utilizar los identificadores de las aplicaciones Django: `domains`, `accounts`, `certificates` y `notifications`.
* La descripción será breve, clara y estará redactada en español.
* No se utilizarán los antiguos prefijos en español (`funcionalidad:`, `correccion:`, `pruebas:` o `documentacion:`).

Ejemplos:

`feat(domains): añadir modelo de dominios y sus pruebas`

`fix(auth): corregir la validación del inicio de sesión`

`docs: actualizar las decisiones técnicas`

Se conservarán en inglés los identificadores, nombres oficiales de tecnologías, comandos y convenciones técnicas que deban mantenerse por compatibilidad.

## **14\. Limitaciones y responsabilidades**

GitHub Copilot es una herramienta de asistencia, no la autoridad técnica del proyecto.

No podrá considerarse que una decisión está aprobada únicamente porque Copilot la haya propuesto.

Las decisiones arquitectónicas, las modificaciones de modelos, las relaciones entre aplicaciones y los contratos de integración deberán seguir los criterios de dirección técnica establecidos en CertiWatch.

Los integrantes deberán comunicar las contradicciones detectadas y no resolverlas mediante cambios unilaterales.

El código generado por IA deberá revisarse, comprenderse y probarse antes de integrarse.

## **15\. Estado de implantación**

A fecha de este documento, se han completado las siguientes actuaciones:

| Actuación | Estado |
| :---- | :---- |
| Creación del Copilot Space CertiWatch | Completada |
| Incorporación del repositorio GitHub | Completada |
| Incorporación de documentación al Space | Completada |
| Configuración de instrucciones del Space | Completada |
| Acceso de Bryan como administrador | Completado |
| Acceso de Fred como editor | Completado |
| Acceso de Xiomara como editor | Completado |
| Acceso general restringido | Configurado |
| Instalación de GitHub Copilot en PyCharm de Bryan | Completada |
| Inicio de sesión de Bryan en Copilot | Completado |
| Prueba de lectura del proyecto local | Completada |
| Creación de `.github/copilot-instructions.md` | Completada |
| Incorporación de nueve documentos a `docs/` | Completada |
| Integración de documentación en `develop` | Completada |
| Comprobación de lectura de instrucciones y decisiones por Copilot en PyCharm | Completada |
| Configuración de Copilot en los equipos de Fred y Xiomara | Pendiente de comprobación |
| Comprobación individual del acceso de Fred y Xiomara al Space | Pendiente |
| Comprobación de actualización de sus repositorios locales | Pendiente |

La configuración de Bryan sirve como procedimiento de referencia para los otros dos integrantes, pero no implica que sus instalaciones estén verificadas.

## **16\. Criterio final**

GitHub Copilot y Copilot Spaces se utilizarán para mejorar la productividad del equipo sin sustituir la documentación, las decisiones técnicas ni la revisión humana.

El procedimiento general será:

1. Consultar el contexto compartido.
2. Revisar las decisiones documentadas.
3. Identificar la tarea asignada.
4. Utilizar Copilot desde el IDE.
5. Revisar el código generado.
6. Ejecutar las pruebas.
7. Guardar los cambios en una rama propia.
8. Solicitar revisión mediante Pull Request.
9. Actualizar la documentación cuando corresponda.

Los tres integrantes deberán seguir este procedimiento para mantener un desarrollo coherente, coordinado y verificable.

---

**Fin del documento.**

&nbsp;