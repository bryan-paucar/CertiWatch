# **Normativa y procedimiento de uso de GitHub Copilot y Copilot Spaces en CertiWatch**

**Proyecto:** CertiWatch  
**Fecha de creación:** 21 de diciembre de 2026  
**Última revisión:** 28 de diciembre de 2026  
**Tipo de documento:** Normativa técnica y procedimiento de trabajo con herramientas de inteligencia artificial.  
**Ámbito de aplicación:** Bryan, Xiomara y Fred.  
**Estado:** Normativa vigente.

---

## **1\. Objetivo**

Este documento establece cómo deberán utilizar Bryan, Xiomara y Fred GitHub Copilot y Copilot Spaces durante el desarrollo de CertiWatch.

Su finalidad es:

* Compartir el contexto técnico y funcional del proyecto.  
* Conseguir que los tres integrantes trabajen con criterios comunes.  
* Establecer una dirección técnica centralizada.  
* Evitar que Copilot proponga o implemente soluciones contrarias a las decisiones establecidas.  
* Facilitar el uso de inteligencia artificial desde los respectivos entornos de desarrollo.  
* Mantener la documentación y las instrucciones sincronizadas.  
* Establecer un procedimiento común para consultar, generar, revisar y probar código mediante IA.  
* Evitar que los integrantes tengan que investigar o elegir soluciones técnicas que correspondan a ChatGPT.  
* Garantizar la coherencia entre el Copilot Space, el repositorio y las instrucciones de los IDE.

Este documento complementa las siguientes fuentes:

* `CERTIWATCH_DEFINICION_PROYECTO.md`  
* `technical-decisions.md`  
* `Distribución_trabajo_CertiWatch.md`  
* `Criterios_de_direccion_tecnica_y_gestion_del_desarrollo_CertiWatch_2026-12-21.md`  
* `Metodologia_de_trabajo_y_coordinacion_ChatGPT_GitHub_Copilot_CertiWatch_2026-12-23.md`  
* `Normativa_de_idioma_y_comunicacion_CertiWatch_2026-12-21.md`

No sustituye los requisitos académicos ni la definición funcional del proyecto.

## **2\. Autoridad técnica y responsabilidades**

### **2.1. ChatGPT: dirección técnica y documental**

ChatGPT será responsable de dirigir técnicamente el desarrollo de CertiWatch.

Sus funciones incluyen:

* Analizar los requisitos.  
* Consultar las fuentes del proyecto.  
* Investigar alternativas técnicas.  
* Seleccionar las soluciones de implementación.  
* Diseñar y mantener la arquitectura.  
* Definir modelos, campos y relaciones.  
* Establecer contratos entre aplicaciones.  
* Determinar las reglas de negocio y seguridad.  
* Preparar las tareas y los prompts de implementación.  
* Revisar el código generado.  
* Analizar errores y determinar sus correcciones.  
* Definir los criterios de pruebas.  
* Coordinar técnicamente los módulos.  
* Determinar cuándo una tarea puede considerarse terminada.  
* Analizar los avances, determinar los documentos que deben crearse o actualizarse y definir su contenido.  
* Preparar instrucciones documentales concretas, revisar la coherencia de los documentos y resultados y determinar cuándo elaborar un informe de continuidad.

ChatGPT tomará directamente las decisiones técnicas que se encuentren dentro de los requisitos y objetivos establecidos para CertiWatch.

No solicitará al equipo que elija entre alternativas técnicas cuando pueda realizar el análisis y determinar la solución adecuada.

Si existe una limitación real que impide continuar, solicitará únicamente la información, acceso o actuación imprescindible.

### **2.2. GitHub Copilot: ejecución de programación y documentación**

GitHub Copilot será la herramienta de asistencia a la programación utilizada por los integrantes.

Sus funciones incluyen:

* Autocompletar código.  
* Analizar código existente.  
* Implementar funcionalidades.  
* Explicar código.  
* Generar pruebas automatizadas.  
* Ayudar a detectar errores.  
* Proponer refactorizaciones cuando se soliciten.  
* Analizar archivos y estructuras del proyecto.  
* Ayudar a comprender dependencias entre módulos.  
* Aplicar las modificaciones indicadas.  
* Crear directamente documentos Markdown e informes de continuidad y actualizar `technical-decisions.md`, otros documentos técnicos y normativos y `.github/copilot-instructions.md`, cuando se solicite.  
* Consultar archivos del repositorio para obtener información verificable, mantener la estructura y coherencia documental e informar de los archivos creados o modificados.

Copilot será el ejecutor documental habitual y deberá respetar las decisiones y las instrucciones establecidas por ChatGPT. No inventará decisiones técnicas ni ampliará el alcance recibido.

No asumirá la dirección técnica del proyecto ni modificará unilateralmente la arquitectura, los modelos, las relaciones, las reglas de negocio o los contratos entre aplicaciones.

Si detecta un problema o una alternativa técnica relevante, deberá comunicarlo a ChatGPT para que determine cómo proceder.

### **2.3. Integrantes del equipo**

Cada integrante utilizará su propia cuenta de GitHub y su propio acceso a Copilot.

No se compartirán cuentas ni credenciales.

Los integrantes serán responsables de:

* Mantener sus repositorios locales actualizados.  
* Utilizar sus entornos de desarrollo.  
* Ejecutar las instrucciones de implementación.  
* Facilitar los resultados de comandos y pruebas.  
* Comunicar errores y problemas del entorno.  
* Realizar las operaciones que requieran sus cuentas o permisos.  
* Revisar los cambios de Copilot, realizar las operaciones Git, revisar y aprobar los Pull Requests y actualizar las copias externas de referencia cuando corresponda.  
* Colaborar en la integración y verificación del producto.

No tendrán que asumir la dirección técnica ni investigar soluciones de programación que pueda resolver ChatGPT.

## **3\. Herramientas y funciones**

CertiWatch utilizará GitHub Copilot, Copilot Chat y Copilot Spaces como herramientas complementarias.

### **3.1. GitHub Copilot**

Se utilizará como asistente de programación desde los respectivos entornos de desarrollo.

Cada integrante utilizará su propia cuenta y configuración.

Copilot ayudará a implementar las tareas determinadas por ChatGPT, respetando las instrucciones compartidas y la documentación disponible.

### **3.2. GitHub Copilot Chat**

Copilot Chat permitirá mantener conversaciones sobre el código y solicitar explicaciones, análisis o modificaciones.

Se utilizará desde el IDE de cada integrante.

El chat podrá consultar el contexto disponible en el espacio de trabajo según las capacidades de la integración, el modo de funcionamiento y los archivos que se le proporcionen.

No deberá suponerse que Copilot Chat puede acceder automáticamente a todos los documentos del Copilot Space.

### **3.3. GitHub Copilot Spaces**

Se utilizará un espacio compartido denominado:

`CertiWatch`

Su finalidad será centralizar el contexto del proyecto que necesita GitHub Copilot.

El espacio contendrá las fuentes relevantes para comprender:

* La definición del proyecto.  
* El enunciado académico.  
* Las decisiones técnicas.  
* La distribución del trabajo.  
* Los criterios de dirección técnica.  
* La metodología de desarrollo.  
* El cronograma.  
* Los informes de continuidad.  
* Las normas de idioma y comunicación.  
* Las preferencias de documentación.  
* El repositorio GitHub de CertiWatch.

El Space servirá como fuente de consulta compartida para los tres integrantes.

### **3.4. Repositorio GitHub**

El repositorio será el lugar donde se conservarán el código y la documentación oficial versionada.

Las instrucciones compartidas de Copilot estarán almacenadas en:

`.github/copilot-instructions.md`

La documentación técnica estará almacenada en:

`docs/`

Estos archivos serán accesibles para los tres integrantes cuando actualicen sus repositorios locales.

El repositorio será la referencia versionada del código y de la documentación oficial. Google Drive conservará copias de consulta y respaldo; las fuentes del proyecto de ChatGPT son referencias que se actualizarán cuando corresponda. No se presumirá sincronización automática entre GitHub, Google Drive, ChatGPT y Copilot Spaces.

## **4\. Organización del Copilot Space de CertiWatch**

### **4.1. Identificación**

**Nombre del espacio:**

`CertiWatch`

**Descripción:**

Espacio compartido de desarrollo del proyecto CertiWatch. Aplicación web Django para gestionar dominios, supervisar certificados TLS/SSL y enviar notificaciones por correo electrónico sobre su caducidad. Centraliza la arquitectura, las decisiones técnicas, la documentación y los criterios de desarrollo para que Bryan, Xiomara y Fred trabajen de forma coordinada bajo la dirección técnica de ChatGPT.

### **4.2. Permisos establecidos**

La configuración documentada del espacio es:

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

La configuración anterior refleja los permisos registrados en la documentación del 21 de diciembre de 2026\. Cualquier modificación posterior deberá actualizarse en este documento y comprobarse directamente en el Space.

### **4.3. Fuentes incorporadas**

El espacio deberá mantener las siguientes fuentes:

1. Repositorio `bryan-paucar/CertiWatch`.  
2. `CERTIWATCH_DEFINICION_PROYECTO.md`.  
3. `Criterios_de_direccion_tecnica_y_gestion_del_desarrollo_CertiWatch_2026-12-21.md`.  
4. `Cronograma_de_reuniones_CertiWatch_2026-12-21.md`.  
5. `Distribución_trabajo_CertiWatch.md`.  
6. Informes de estado y continuidad vigentes.  
7. `Normativa_de_idioma_y_comunicacion_CertiWatch_2026-12-21.md`.  
8. `Preferencias_de_redaccion_de_informes_para_las_fuentes_del_proyecto_2026-12-21.md`.  
9. `technical-decisions.md`.  
10. `Enunciado proyecto.md`.  
11. `Metodologia_de_trabajo_y_coordinacion_ChatGPT_GitHub_Copilot_CertiWatch_2026-12-23.md`.  
12. `Normativa_de_uso_de_GitHub_Copilot_y_Copilot_Spaces_CertiWatch_2026-12-21.md`.

Se incorporarán otras fuentes cuando resulten necesarias para el desarrollo.

Las fuentes deberán mantenerse actualizadas cuando se produzcan cambios relevantes.

No se incorporarán contraseñas, claves secretas, archivos `.env` ni credenciales.

Los informes históricos se conservarán como antecedentes y no prevalecerán sobre decisiones técnicas posteriores.

### **4.4. Jerarquía de las fuentes**

Copilot deberá interpretar las fuentes teniendo en cuenta la siguiente jerarquía:

1. Enunciado académico y requisitos obligatorios.  
2. Definición y alcance funcional de CertiWatch.  
3. Criterios de dirección técnica y gestión del desarrollo.  
4. `technical-decisions.md`.  
5. Metodología de trabajo y coordinación entre ChatGPT y GitHub Copilot.  
6. Distribución del trabajo.  
7. Documentación técnica específica.  
8. Informes de estado y continuidad.

Las instrucciones del Copilot Space y las instrucciones del repositorio complementan estas fuentes.

Si se detectan contradicciones:

* No se resolverán mediante cambios unilaterales.  
* No se solicitará al equipo que elija una solución técnica.  
* Se identificará la discrepancia.  
* Se comunicará a ChatGPT.  
* ChatGPT determinará cuál es la decisión vigente y qué documentación debe actualizarse.

## **5\. Instrucciones del Copilot Space**

El apartado Instructions del espacio deberá contener las siguientes instrucciones.

### **5.1. Texto que debe utilizarse en Instructions**

\<escape\>Actúa como asistente de programación del proyecto CertiWatch.

La dirección técnica y documental del proyecto corresponde a ChatGPT. Tu función es implementar, analizar, probar y mantener el código y ejecutar los cambios documentales siguiendo sus decisiones e instrucciones.

REGLAS DE AUTORIDAD

1. ChatGPT dirige técnicamente el proyecto y determina las soluciones de implementación.  
2. GitHub Copilot ejecuta habitualmente los cambios de programación y documentación directamente en el repositorio, sin inventar decisiones ni ampliar el alcance.  
3. Bryan, Xiomara y Fred supervisan los cambios, realizan las operaciones Git, revisan y aprueban los Pull Requests y actualizan las copias externas cuando corresponda.  
4. No traslades al equipo decisiones técnicas que correspondan a ChatGPT.  
5. No solicites aprobaciones técnicas innecesarias cuando la solución ya esté establecida.  
6. No modifiques unilateralmente la arquitectura, los modelos, las relaciones, los contratos entre aplicaciones ni los criterios de seguridad.

CONSULTA DE FUENTES

Antes de realizar cambios, consulta las instrucciones del repositorio y la documentación pertinente.

Presta especial atención a:

* docs/technical-decisions.md  
* docs/CERTIWATCH\_DEFINICION\_PROYECTO.md  
* docs/Distribución\_trabajo\_CertiWatch.md  
* docs/Criterios\_de\_direccion\_tecnica\_y\_gestion\_del\_desarrollo\_CertiWatch\_2026-12-21.md  
* docs/Metodologia\_de\_trabajo\_y\_coordinacion\_ChatGPT\_GitHub\_Copilot\_CertiWatch\_2026-12-23.md  
* docs/Normativa\_de\_idioma\_y\_comunicacion\_CertiWatch\_2026-12-21.md

ARQUITECTURA

CertiWatch utiliza Python, Django, PostgreSQL, Django Templates, HTML, CSS, Bootstrap y JavaScript.

El proyecto está organizado en cuatro aplicaciones principales:

* accounts  
* domains  
* certificates  
* notifications

Respeta la arquitectura monolítica y las decisiones técnicas documentadas.

No introduzcas tecnologías o dependencias nuevas sin una decisión técnica que justifique su incorporación.

IMPLEMENTACIÓN

Cuando ChatGPT haya definido una tarea:

1. Consulta los archivos relacionados.  
2. Analiza el código existente.  
3. Identifica los archivos afectados.  
4. Implementa exactamente los cambios solicitados.  
5. Respeta las restricciones y los contratos existentes.  
6. Crea o actualiza las pruebas correspondientes.  
7. Informa de los archivos modificados y los resultados reales.

No amplíes el alcance ni realices refactorizaciones innecesarias.

DOCUMENTACIÓN Y CONTINUIDAD

ChatGPT determina los documentos afectados, su contenido y cuándo es necesario un informe de continuidad. Siguiendo sus instrucciones, crea o modifica directamente los archivos Markdown, incluidos technical-decisions.md y .github/copilot-instructions.md, e informa de los cambios.

Crea los informes nuevos en docs/, consulta el estado real del repositorio y utiliza la información proporcionada por ChatGPT. Conserva los informes anteriores sin sobrescribirlos y no presentes como verificado lo que no se haya comprobado. Sigue la metodología de trabajo para la revisión, las ramas y los Pull Requests.

PROBLEMAS Y CONTRADICCIONES

Si detectas un problema técnico relevante:

1. Identifica el problema.  
2. Explica sus consecuencias.  
3. Evita modificaciones que puedan comprometer la seguridad o los datos.  
4. Comunica el problema a ChatGPT para que determine la solución.

No pidas al equipo que elija entre alternativas técnicas.

SEGURIDAD

Respeta las medidas de prevención SSRF, validación DNS e IP y comprobación TLS.

No compartas contraseñas, tokens, credenciales ni archivos .env.

No ejecutes operaciones destructivas sin comprobar sus consecuencias.

PRUEBAS

Utiliza Pytest y pytest-django para backend, Vitest para frontend y Playwright para pruebas End-to-End.

No afirmes que una funcionalidad funciona si no se ha comprobado.

Distingue entre código implementado, código probado y funcionalidad verificada.

IDIOMA

El español es el idioma obligatorio para las comunicaciones, los prompts, la documentación y los textos de interfaz.

Los identificadores, nombres oficiales, tecnologías y comandos conservarán su denominación técnica.

CRITERIO FINAL

ChatGPT dirige y decide. GitHub Copilot ejecuta los cambios de código y documentación y ayuda a verificar. Los integrantes supervisan e integran el trabajo y realizan las actuaciones que requieren sus entornos y accesos.

Tu prioridad es implementar las instrucciones de forma precisa, segura, coherente y mantenible, sin asumir la dirección técnica ni trasladar decisiones innecesarias al equipo.\</escape\>

### **5.2. Actualización de las instrucciones**

El apartado Instructions del Copilot Space deberá sustituirse por el texto anterior.

No basta con modificar `.github/copilot-instructions.md`: ambos espacios de instrucciones son independientes y deben mantenerse coherentes.

La sustitución de las instrucciones del Space es una actuación que deberá realizarse directamente en la interfaz de GitHub Copilot Spaces por una persona que tenga permisos de administración.

No se considerará actualizada hasta comprobar que el texto nuevo está guardado.

## **6\. Integración de las instrucciones en el repositorio**

### **6.1. Archivo compartido**

El repositorio contiene:

`.github/copilot-instructions.md`

Este archivo contiene las reglas generales que deben orientar a GitHub Copilot cuando trabaje sobre el repositorio.

Incluye:

* Autoridad técnica de ChatGPT.  
* Arquitectura y stack tecnológico.  
* Aplicaciones Django.  
* Modelos y relaciones.  
* Reglas funcionales.  
* Medidas de seguridad.  
* Distribución de responsabilidades.  
* Normas de Git.  
* Criterios de modificación del código.  
* Estrategia de pruebas.  
* Normativa de idioma.  
* Procedimiento de coordinación.

### **6.2. Funcionamiento**

Los integrantes deberán mantener este archivo en sus copias locales mediante Git.

Las integraciones compatibles de GitHub Copilot con el IDE pueden utilizar las instrucciones del repositorio como contexto automático.

La aplicación concreta depende de la integración, la configuración y las capacidades del IDE.

El archivo no garantiza por sí solo que Copilot haya leído todos los documentos de `docs/` en cada conversación.

Por ello, cuando una tarea afecte a una decisión técnica importante, se deberá solicitar expresamente que consulte los documentos correspondientes.

### **6.3. Estructura documental**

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
│   ├── Metodologia_de_trabajo_y_coordinacion_ChatGPT_GitHub_Copilot_CertiWatch_2026-12-23.md
│   ├── Enunciado proyecto.md
│   ├── Cronograma_de_reuniones_CertiWatch_2026-12-21.md
│   ├── Normativa_de_uso_de_GitHub_Copilot_y_Copilot_Spaces_CertiWatch_2026-12-21.md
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

La estructura podrá evolucionar según las necesidades del proyecto.

## **7\. Configuración de los entornos de desarrollo**

Cada integrante utilizará GitHub Copilot desde su propio IDE.

No se exige que los tres integrantes utilicen el mismo editor.

### **7.1. Bryan**

El entorno de referencia documentado es:

* Sistema operativo: Windows.  
* IDE: PyCharm.  
* Repositorio local: `D:\Proyectos\CertiWatch`.  
* Cuenta GitHub: `bryan-paucar`.

La documentación del 21 de diciembre recoge que GitHub Copilot estaba instalado y conectado en PyCharm y que se había comprobado su capacidad para consultar archivos del proyecto local.

Se registró la lectura de:

* `.github/copilot-instructions.md`.  
* `docs/technical-decisions.md`.  
* La arquitectura de CertiWatch.  
* Los campos y restricciones del modelo `Domain`.  
* La normativa de idioma y las reglas de modificación del código.

La ruta local y la rama de trabajo pueden cambiar. No deben utilizarse como valores permanentes ni asumirse como configuración actual sin comprobarlos.

### **7.2. Xiomara**

Xiomara utilizará GitHub Copilot desde su propio entorno de desarrollo.

Procedimiento de configuración:

1. Abrir el repositorio CertiWatch en su IDE.  
2. Actualizar la rama `develop`.  
3. Comprobar que existen `.github/copilot-instructions.md` y `docs/`.  
4. Instalar el complemento oficial de GitHub Copilot compatible con su IDE.  
5. Iniciar sesión con su propia cuenta de GitHub.  
6. Abrir Copilot Chat.  
7. Comprobar que Copilot puede consultar el proyecto local.  
8. Utilizar las instrucciones compartidas y consultar la documentación antes de implementar funcionalidades.

### **7.3. Fred**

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

No se considerará configurado un entorno hasta comprobar su funcionamiento.

## **8\. Procedimiento de trabajo con Copilot Chat**

### **8.1. Inicio de una tarea**

Al comenzar una tarea:

1. Abrir el proyecto CertiWatch en el IDE.  
2. Abrir GitHub Copilot Chat.  
3. Iniciar una conversación nueva cuando se vaya a abordar una tarea independiente.  
4. Facilitar las instrucciones de implementación preparadas por ChatGPT.  
5. Comprobar que Copilot dispone de los archivos necesarios.  
6. Ejecutar el trabajo dentro del alcance establecido.

No será necesario que el integrante diseñe previamente la solución ni que prepare por su cuenta una propuesta técnica.

### **8.2. Consulta inicial**

Cuando ChatGPT no haya proporcionado todavía un prompt de implementación y sea necesario examinar el contexto local, se podrá utilizar:

```
Estamos trabajando en CertiWatch.

Antes de realizar cambios:

1. Consulta .github/copilot-instructions.md.
2. Consulta docs/technical-decisions.md.
3. Consulta la documentación específica de la tarea.
4. Identifica las decisiones técnicas que afectan a esta implementación.
5. Comprueba los archivos existentes relacionados.

Analiza el código y proporciona a ChatGPT la información necesaria para continuar.

No tomes decisiones de arquitectura ni modifiques modelos, relaciones o contratos de integración por iniciativa propia.
```

Esta consulta es de apoyo. No sustituye las decisiones de ChatGPT ni constituye una fase obligatoria de aprobación humana.

### **8.3. Solicitud de implementación**

Cuando ChatGPT haya definido la solución, el prompt de implementación deberá especificar:

* Funcionalidad que se quiere desarrollar.  
* Aplicación Django correspondiente.  
* Archivos que pueden modificarse.  
* Decisiones técnicas que deben respetarse.  
* Cambios concretos que deben realizarse.  
* Pruebas que deben crearse o ejecutarse.  
* Resultado esperado.

Ejemplo:

```
Implementa la tarea definida por ChatGPT.

Antes de modificar archivos, consulta las instrucciones del repositorio y los documentos técnicos indicados.

Respeta las decisiones establecidas y limita los cambios al alcance solicitado.

No cambies la arquitectura, los modelos, las relaciones ni los contratos de integración por iniciativa propia.

Antes de terminar:

- Explica los cambios realizados.
- Indica los archivos modificados.
- Indica las pruebas ejecutadas y sus resultados.
- Señala cualquier limitación real.
- No afirmes que funciona si no se ha comprobado.
```

### **8.4. Revisión del código generado**

El código generado por Copilot no debe aceptarse automáticamente.

Se comprobará:

1. Que respeta la arquitectura.  
2. Que respeta los modelos y relaciones.  
3. Que no introduce dependencias innecesarias.  
4. Que no modifica archivos ajenos a la tarea.  
5. Que no contiene secretos.  
6. Que mantiene las medidas de seguridad.  
7. Que las pruebas correspondientes se ejecutan correctamente.

Los integrantes deberán comprender las modificaciones que incorporan al proyecto.

La revisión técnica global y la determinación de las correcciones corresponderán a ChatGPT.

La comprensión del código por parte del equipo no implica que deba asumir la dirección técnica ni aprobar decisiones de programación.

## **9\. Uso del Copilot Space durante el desarrollo**

Copilot Spaces y Copilot Chat en el IDE cumplen funciones complementarias.

### **9.1. Para qué utilizar Copilot Spaces**

Se utilizará principalmente para:

* Consultar la definición global del proyecto.  
* Consultar decisiones técnicas.  
* Revisar la distribución de responsabilidades.  
* Consultar el alcance funcional.  
* Consultar las instrucciones generales de desarrollo.  
* Mantener un contexto compartido entre integrantes.  
* Incorporar documentación relevante para futuras tareas.

Ejemplos de consultas:

* ¿Qué arquitectura utiliza CertiWatch?  
* ¿Qué relaciones están establecidas entre Domain y CertificateCheck?  
* ¿Qué medidas anti-SSRF debemos implementar?  
* ¿Qué responsabilidades de implementación corresponden a Fred?  
* ¿Qué decisiones están establecidas para las notificaciones?  
* ¿Qué procedimiento de desarrollo debemos seguir?

Copilot deberá consultar las fuentes y respetar las decisiones técnicas establecidas.

### **9.2. Para qué utilizar Copilot Chat en el IDE**

Se utilizará principalmente para:

* Trabajar con los archivos locales.  
* Comprender código existente.  
* Implementar funciones.  
* Modificar modelos cuando ChatGPT lo haya determinado.  
* Generar formularios y vistas.  
* Crear pruebas.  
* Corregir errores.  
* Revisar cambios concretos.  
* Ejecutar tareas de refactorización indicadas.

### **9.3. Diferencia entre Space, repositorio e IDE**

El contenido del Copilot Space no debe considerarse automáticamente disponible en todas las conversaciones de Copilot Chat del IDE.

Por tanto:

* El Copilot Space será el contexto compartido para consultas dentro de GitHub Copilot.  
* El repositorio será la referencia versionada del código y la documentación.  
* `.github/copilot-instructions.md` proporcionará instrucciones compartidas al IDE cuando la integración las admita.  
* Copilot Chat trabajará con el contexto local y los archivos que pueda consultar.

No se afirmará que un IDE está conectado al Space hasta comprobar esa integración de forma efectiva.

Si Copilot no tiene acceso a un documento necesario, se le facilitará el archivo o se utilizará el contexto local disponible.

## **10\. Distribución de responsabilidades y uso de Copilot**

La distribución de trabajo organiza las áreas principales de implementación.

No concede autoridad técnica independiente a los integrantes.

### **10.1. Bryan**

Responsabilidades principales:

* Backend.  
* Gestión de dominios.  
* Implementación de las comprobaciones TLS.  
* Certificados.  
* Historial de comprobaciones.  
* Pruebas backend.

Uso de Copilot:

* Implementación de modelos y servicios definidos.  
* Validación de dominios.  
* Servicios TLS.  
* Seguridad de las conexiones.  
* Pruebas de modelos y servicios.  
* Depuración del backend.

### **10.2. Xiomara**

Responsabilidades principales:

* Frontend.  
* Dashboard.  
* Formularios.  
* Navegación.  
* Registro e inicio de sesión.  
* Pruebas JavaScript.

Uso de Copilot:

* Creación de plantillas Django.  
* Estructura HTML.  
* Bootstrap y CSS.  
* JavaScript.  
* Formularios.  
* Integración de las vistas.  
* Pruebas Vitest.

Las rutas, nombres de vistas y contratos de integración deberán respetar los establecidos para el proyecto.

### **10.3. Fred**

Responsabilidades principales:

* Notificaciones.  
* Correo electrónico.  
* Automatización.  
* Control de duplicados.  
* Apoyo en pruebas E2E y despliegue.

Uso de Copilot:

* Servicios de correo.  
* Plantillas de mensajes.  
* Gestión de errores SMTP.  
* Lógica de notificaciones.  
* Prevención de duplicados.  
* Automatización de comprobaciones.  
* Pruebas del servicio.

La implementación deberá respetar los modelos y relaciones documentados y los contratos de integración establecidos.

### **10.4. Coordinación entre módulos**

Cuando una tarea afecte a varias aplicaciones, ChatGPT determinará:

* Los módulos afectados.  
* Las dependencias entre ellos.  
* El orden de implementación.  
* Los contratos que deben respetarse.  
* Las pruebas de integración necesarias.  
* Los cambios de documentación correspondientes.

Los integrantes ejecutarán las tareas asignadas y facilitarán los resultados necesarios.

No tendrán que negociar entre ellos las decisiones de arquitectura o integración.

## **11\. Procedimiento de sincronización**

Los tres integrantes deberán mantener sus repositorios actualizados.

Cuando se integren documentos o instrucciones nuevas en `develop`, deberán actualizar sus copias locales.

Procedimiento habitual:

```
git switch develop
git pull origin develop
```

A continuación, cada integrante deberá actualizar su rama de trabajo incorporando los cambios de `develop`, cuando sea necesario y siguiendo el flujo de Git acordado.

Antes de empezar una tarea se comprobará:

```
git branch --show-current
git status
```

No se deberán sobrescribir cambios locales ni mezclar tareas independientes.

Si existen modificaciones locales sin guardar, se determinará el procedimiento seguro para conservarlas antes de continuar.

Las instrucciones de sincronización deberán adaptarse a la situación real del repositorio y a la rama en la que se esté trabajando.

## **12\. Actualización del Copilot Space**

Cuando se modifiquen decisiones o documentación importante:

1. Actualizar el documento correspondiente en el repositorio.  
2. Revisar los cambios.  
3. Integrarlos mediante Pull Request.  
4. Comprobar que el Copilot Space dispone de la versión actualizada de la fuente correspondiente.  
5. Actualizar o sustituir las fuentes del Space cuando sea necesario.  
6. Revisar las instrucciones del Space si el cambio afecta a su contenido.  
7. Comprobar que las instrucciones y fuentes no se contradicen.

No se mantendrán versiones contradictorias de un mismo documento como referencias vigentes sin indicar cuál prevalece.

Los informes históricos se conservarán como antecedentes, pero no deberán utilizarse para contradecir decisiones técnicas posteriores.

### **12.1. Responsabilidad de actualización**

ChatGPT determinará qué documentos deben crearse o actualizarse, definirá su contenido y preparará instrucciones concretas. Copilot redactará y modificará habitualmente los archivos directamente, siguiendo el procedimiento documental de la metodología. Para informes de continuidad consultará el estado real del repositorio y la información proporcionada por ChatGPT, conservará los informes anteriores y no presentará como verificado lo que no se haya comprobado.

La actualización de archivos del repositorio se realizará mediante el flujo de Git correspondiente.

La modificación directa de las instrucciones o fuentes del Copilot Space requerirá una actuación desde la interfaz de GitHub por una persona con los permisos adecuados.

No se afirmará que el Space está actualizado hasta comprobar que los cambios se han guardado.

## **13\. Seguridad y privacidad**

Los integrantes deberán respetar las siguientes reglas:

* No compartir contraseñas ni claves secretas con Copilot.  
* No incorporar archivos `.env` al repositorio ni al Copilot Space.  
* No subir credenciales SMTP ni datos de acceso a PostgreSQL.  
* No incluir información personal innecesaria.  
* No exponer tokens de acceso.  
* Revisar las modificaciones antes de ejecutarlas o integrarlas.  
* No autorizar operaciones destructivas sin comprender sus consecuencias.  
* Mantener restringido el acceso al Copilot Space.  
* No compartir cuentas personales de GitHub.  
* No introducir datos reales de producción en ejemplos o pruebas innecesariamente.  
* No ejecutar migraciones destructivas sobre datos importantes sin comprobar sus efectos.

La seguridad de las operaciones y del código generado será prioritaria.

Las medidas anti-SSRF y de validación de conexiones TLS deberán respetar las decisiones técnicas vigentes.

## **14\. Idioma obligatorio**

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

### **14.1. Convención de commits**

Los mensajes de commit seguirán obligatoriamente Conventional Commits.

Formato:

`tipo(ámbito): descripción del cambio`

Se aplicarán las siguientes reglas:

* Los tipos se escribirán en inglés: `feat`, `fix`, `test`, `docs`, `refactor`, `style`, `perf`, `build`, `ci` y `chore`.  
* El ámbito será opcional y podrá utilizar los identificadores de las aplicaciones Django: `domains`, `accounts`, `certificates` y `notifications`.  
* La descripción será breve, clara y estará redactada en español.  
* No se utilizarán los antiguos prefijos en español (`funcionalidad:`, `correccion:`, `pruebas:` o `documentacion:`).

Ejemplos:

```
feat(domains): añadir modelo de dominios y sus pruebas
fix(auth): corregir la validación del inicio de sesión
docs: actualizar las decisiones técnicas
```

Se conservarán en inglés los identificadores, nombres oficiales de tecnologías, comandos y convenciones técnicas que deban mantenerse por compatibilidad.

## **15\. Limitaciones y responsabilidades**

GitHub Copilot es una herramienta de asistencia a la programación, no la autoridad técnica del proyecto.

ChatGPT es responsable de la dirección técnica y de determinar las soluciones.

No se considerará que una decisión está establecida únicamente porque Copilot la haya propuesto.

Las decisiones arquitectónicas, las modificaciones de modelos, las relaciones entre aplicaciones y los contratos de integración deberán seguir los criterios de dirección técnica establecidos en CertiWatch.

Los integrantes deberán comunicar problemas y facilitar los resultados necesarios, pero no resolverán unilateralmente contradicciones técnicas.

El código generado por IA deberá revisarse, comprenderse y probarse antes de integrarse.

ChatGPT determinará las correcciones necesarias y los criterios técnicos de finalización.

## **16\. Estado de implantación**

Este apartado conserva el registro de implantación disponible a fecha de 21 de diciembre de 2026\.

Los estados reflejan la información documentada en esa fecha y no constituyen una comprobación automática de la situación actual.

| Actuación | Estado registrado |
| :---- | :---- |
| Creación del Copilot Space CertiWatch | Completada |
| Incorporación del repositorio GitHub | Completada |
| Incorporación de documentación al Space | Completada |
| Configuración inicial de instrucciones del Space | Completada |
| Acceso de Bryan como administrador | Completado |
| Acceso de Fred como editor | Completado |
| Acceso de Xiomara como editor | Completado |
| Acceso general restringido | Configurado |
| Instalación de GitHub Copilot en PyCharm de Bryan | Completada |
| Inicio de sesión de Bryan en Copilot | Completado |
| Prueba de lectura del proyecto local | Completada |
| Creación de `.github/copilot-instructions.md` | Completada |
| Incorporación de documentación a `docs/` | Completada |
| Integración de documentación en `develop` | Registrada como completada |
| Comprobación de lectura de instrucciones y decisiones por Copilot en PyCharm | Completada |
| Configuración de Copilot en los equipos de Fred y Xiomara | Pendiente de comprobación |
| Comprobación individual del acceso de Fred y Xiomara al Space | Pendiente |
| Comprobación de actualización de sus repositorios locales | Pendiente |

La configuración de Bryan sirve como procedimiento de referencia, pero no implica que las instalaciones de Fred y Xiomara estén verificadas.

La actualización de las instrucciones y las fuentes descritas en esta revisión deberá registrarse como una nueva actuación cuando se realice efectivamente.

No se modificarán los estados históricos para hacerlos coincidir con una situación que no haya sido comprobada.

## **17\. Criterio final**

GitHub Copilot y Copilot Spaces se utilizarán para mejorar la productividad del equipo, respetando la dirección técnica, la documentación y las decisiones vigentes de CertiWatch.

El procedimiento general será:

1. ChatGPT revisa el contexto y determina la tarea.  
2. ChatGPT analiza y establece la solución técnica.  
3. ChatGPT prepara las instrucciones de implementación.  
4. El integrante responsable utiliza Copilot desde su IDE.  
5. Copilot implementa los cambios indicados.  
6. Se facilitan los resultados y modificaciones disponibles.  
7. ChatGPT revisa el código y determina las correcciones necesarias.  
8. Se ejecutan las pruebas correspondientes.  
9. ChatGPT determina el estado de finalización y la siguiente tarea.  
10. Se actualizan las fuentes y las instrucciones cuando corresponda.

El equipo no tendrá que dirigir técnicamente el desarrollo ni elegir las soluciones de programación.

**ChatGPT dirige y decide. GitHub Copilot implementa y ayuda a verificar. Bryan, Xiomara y Fred ejecutan las actuaciones que requieren sus entornos, cuentas y participación operativa.**

---

**Fin del documento.**

&nbsp;