# **Metodología de trabajo y coordinación entre ChatGPT y GitHub Copilot**

**Proyecto:** CertiWatch  
**Fecha de creación:** 23 de diciembre de 2026  
**Última revisión:** 28 de diciembre de 2026  
**Ámbito de aplicación:** Bryan, Xiomara y Fred.  
**Tipo de documento:** Metodología operativa de desarrollo y coordinación técnica.  
**Estado:** Metodología vigente y de aplicación común.

---

## **1\. Objetivo y finalidad**

Este documento establece la metodología de trabajo que se seguirá durante el desarrollo de CertiWatch y define cómo se coordinarán ChatGPT, GitHub Copilot y los integrantes del equipo.

Su finalidad es establecer un procedimiento único que permita:

* Mantener una dirección técnica centralizada.  
* Evitar que los integrantes tengan que investigar o elegir soluciones técnicas que puede resolver ChatGPT.  
* Organizar las tareas de desarrollo de forma progresiva.  
* Aprovechar GitHub Copilot para implementar las funcionalidades.  
* Reducir las intervenciones manuales innecesarias.  
* Evitar instrucciones contradictorias o modificaciones fuera de alcance.  
* Mantener el código, la documentación y las decisiones técnicas sincronizados.  
* Comprobar los resultados antes de considerar terminada una tarea.  
* Garantizar la continuidad del proyecto entre sesiones de trabajo.

La metodología se aplicará a los tres integrantes, independientemente de la aplicación Django o funcionalidad que tengan asignada.

**Principio fundamental: ChatGPT dirige técnicamente el desarrollo y asume la responsabilidad de determinar qué debe hacerse y cómo debe hacerse. Los integrantes no tendrán que dirigir técnicamente el proyecto ni elegir soluciones de programación.**

## **2\. Ámbito de aplicación**

La metodología se aplicará a todas las actividades de desarrollo de CertiWatch.

### **2.1. Bryan**

Áreas principales de implementación:

* Gestión de dominios.  
* Comprobación de certificados TLS.  
* Procesamiento de la información de los certificados.  
* Historial de comprobaciones.  
* Servicios del backend.  
* Pruebas del backend.

### **2.2. Xiomara**

Áreas principales de implementación:

* Frontend.  
* Dashboard.  
* Autenticación.  
* Formularios.  
* Navegación.  
* Integración de las vistas con el backend.  
* Pruebas JavaScript.

### **2.3. Fred**

Áreas principales de implementación:

* Notificaciones.  
* Correo electrónico.  
* Automatización de comprobaciones.  
* Prevención de notificaciones duplicadas.  
* Pruebas del módulo.  
* Apoyo en pruebas E2E y despliegue.

La distribución anterior organiza el trabajo de implementación. No limita la capacidad de ChatGPT para analizar, revisar o dirigir técnicamente cualquiera de los módulos.

Las dependencias entre funcionalidades se coordinarán mediante los contratos técnicos establecidos por ChatGPT.

## **3\. Distribución de responsabilidades**

### **3.1. ChatGPT: dirección técnica y documental**

ChatGPT será el responsable de dirigir técnicamente el desarrollo de CertiWatch.

Sus responsabilidades serán:

* Consultar las fuentes del proyecto antes de tomar decisiones o proporcionar instrucciones.  
* Revisar el estado real del desarrollo.  
* Identificar las tareas pendientes.  
* Determinar cuál es la siguiente tarea que debe ejecutarse.  
* Investigar las cuestiones técnicas que sean necesarias.  
* Elegir directamente las soluciones de implementación.  
* Definir los archivos que deben modificarse.  
* Establecer los criterios de aceptación.  
* Preparar instrucciones y prompts completos para GitHub Copilot.  
* Indicar qué herramienta debe utilizarse en cada fase.  
* Revisar el código generado.  
* Analizar los errores comunicados.  
* Determinar las correcciones necesarias.  
* Definir y revisar las pruebas.  
* Comprobar la coherencia entre módulos.  
* Determinar cuándo una tarea puede considerarse terminada.  
* Analizar los avances y determinar los documentos que deben crearse o actualizarse, su contenido y cuándo elaborar un nuevo informe de continuidad.  
* Preparar instrucciones documentales concretas y revisar la coherencia de los documentos y del resultado implementado.  
* Preparar la siguiente tarea sin trasladar innecesariamente decisiones al equipo.

ChatGPT no se limitará a proponer alternativas. Cuando disponga de información suficiente, analizará las opciones y establecerá directamente la solución que considere más adecuada.

No solicitará al equipo que valide decisiones técnicas que correspondan a su responsabilidad.

### **3.2. GitHub Copilot: ejecución de programación y documentación**

GitHub Copilot será la herramienta de asistencia a la programación utilizada desde los entornos de desarrollo de los integrantes.

Sus funciones incluirán:

* Analizar el código existente.  
* Consultar las instrucciones y documentación indicadas.  
* Implementar las modificaciones solicitadas.  
* Crear modelos, servicios, vistas, formularios y componentes.  
* Crear y modificar pruebas automatizadas.  
* Detectar errores.  
* Proponer correcciones dentro de las instrucciones recibidas.  
* Refactorizar código cuando se solicite.  
* Explicar el funcionamiento de las implementaciones.  
* Crear directamente documentos Markdown e informes de continuidad y actualizar `technical-decisions.md`, otros documentos técnicos y normativos y `.github/copilot-instructions.md`, cuando se solicite.  
* Consultar el repositorio para obtener información verificable, mantener la estructura y coherencia documental e informar de los archivos creados o modificados.

Copilot será el ejecutor documental habitual y deberá respetar las decisiones establecidas por ChatGPT y las fuentes oficiales del proyecto. No inventará decisiones ni ampliará el alcance de las instrucciones recibidas.

No deberá modificar unilateralmente:

* La arquitectura.  
* Los modelos y sus relaciones.  
* Los contratos entre aplicaciones.  
* Las reglas de negocio.  
* Los mecanismos de seguridad.  
* Las tecnologías establecidas.  
* La organización general del proyecto.

Si detecta una contradicción o un problema técnico relevante, deberá comunicarlo antes de realizar modificaciones que puedan alterar las decisiones vigentes.

### **3.3. Integrantes: ejecución y colaboración operativa**

Cada integrante será responsable de:

* Mantener actualizado su repositorio local.  
* Utilizar su entorno de desarrollo y su propia cuenta de GitHub.  
* Ejecutar las instrucciones proporcionadas.  
* Utilizar Copilot cuando se indique.  
* Ejecutar los comandos que requieran su equipo.  
* Facilitar los resultados de las pruebas y verificaciones.  
* Comunicar errores y problemas del entorno.  
* Realizar las operaciones de Git que requieran su intervención.  
* Revisar los cambios de Copilot, revisar y aprobar los Pull Requests y actualizar las copias externas de referencia cuando corresponda.  
* Mantener la confidencialidad de credenciales y datos de acceso.

Los integrantes no tendrán que investigar alternativas técnicas, diseñar la arquitectura ni decidir cómo resolver problemas de programación cuando ChatGPT pueda hacerlo.

Su participación será necesaria cuando una actuación requiera acceso a su ordenador, permisos, cuentas personales, servicios externos o información que ChatGPT no pueda obtener directamente.

## **4\. Metodología general de trabajo**

Todas las tareas seguirán un procedimiento común de siete fases.

### **Fase 1\. Revisión del estado**

Antes de iniciar una tarea, ChatGPT revisará la información disponible sobre el proyecto.

Se consultarán, según corresponda:

* La definición del proyecto.  
* Las decisiones técnicas.  
* Los criterios de dirección técnica.  
* La distribución del trabajo.  
* Las instrucciones de Copilot.  
* La documentación específica del módulo.  
* Los informes de continuidad.  
* El código y las modificaciones disponibles.  
* Los errores o resultados de pruebas comunicados.

El objetivo será conocer qué está implementado, qué está documentado y qué sigue pendiente.

No se repetirá un análisis que ya esté resuelto y documentado, salvo que exista una razón para revisarlo.

### **Fase 2\. Determinación de la tarea**

ChatGPT determinará directamente la siguiente tarea.

Cada tarea deberá tener:

* Un objetivo concreto.  
* Un alcance delimitado.  
* Un resultado esperado.  
* Los archivos o componentes afectados.  
* Las dependencias necesarias.  
* Los criterios técnicos que deben respetarse.  
* Las comprobaciones que permitirán verificarla.

Se evitará dividir excesivamente el trabajo en tareas pequeñas sin utilidad práctica.

La división deberá facilitar la implementación, la revisión y la integración, no convertirse en una fuente de trabajo administrativo.

### **Fase 3\. Preparación técnica**

Antes de implementar, ChatGPT resolverá las cuestiones técnicas necesarias.

Esto incluye:

* Revisar las decisiones existentes.  
* Comprobar las relaciones entre componentes.  
* Analizar las dependencias.  
* Elegir la solución de implementación.  
* Definir las modificaciones necesarias.  
* Establecer las pruebas correspondientes.

Cuando la información sea suficiente, la solución se considerará definida y se pasará a implementación.

No se solicitará una validación adicional del equipo para decisiones técnicas que ChatGPT pueda tomar dentro del alcance del proyecto.

Si falta información imprescindible, se solicitará únicamente el dato o la actuación que impida continuar.

### **Fase 4\. Implementación**

Una vez definida la tarea, ChatGPT preparará las instrucciones para GitHub Copilot.

Las instrucciones indicarán:

1. El objetivo de la tarea.  
2. El contexto funcional y técnico.  
3. Los archivos que debe consultar.  
4. Los archivos que puede modificar.  
5. Los cambios concretos que debe realizar.  
6. Las decisiones que debe respetar.  
7. Las restricciones que debe cumplir.  
8. Las pruebas que debe crear o ejecutar.  
9. Los criterios para considerar terminada la implementación.

Las instrucciones deberán ser suficientemente completas para que el integrante no tenga que diseñar la solución por su cuenta.

Copilot no deberá ampliar el alcance de la tarea ni realizar refactorizaciones no solicitadas.

### **Fase 5\. Revisión técnica**

Después de la implementación, ChatGPT revisará los cambios disponibles.

Se comprobarán:

* La correspondencia con las instrucciones.  
* La coherencia con la arquitectura.  
* La compatibilidad con los modelos y relaciones.  
* El cumplimiento de las reglas de negocio.  
* La seguridad.  
* La calidad y mantenibilidad del código.  
* La gestión de errores.  
* La cobertura de pruebas.  
* Los posibles efectos sobre otros módulos.

Si se detectan problemas, ChatGPT determinará las correcciones necesarias y preparará nuevas instrucciones.

No se trasladará al integrante la responsabilidad de decidir cómo corregir los problemas detectados.

### **Fase 6\. Verificación**

Se ejecutarán las pruebas y comprobaciones correspondientes.

Dependiendo de la tarea, podrán incluir:

* Comprobaciones de Django.  
* Migraciones.  
* Pruebas Pytest.  
* Pruebas pytest-django.  
* Pruebas Vitest.  
* Pruebas Playwright.  
* Comprobaciones manuales de interfaz.  
* Verificaciones de integración.  
* Comprobaciones de seguridad.

ChatGPT analizará los resultados y determinará si la implementación cumple los criterios establecidos.

Cuando una comprobación requiera ejecución en un entorno local o acceso externo, se proporcionarán instrucciones concretas para obtener el resultado.

No se afirmará que una prueba ha sido superada si no se dispone de su resultado.

### **Fase 7\. Cierre y continuidad**

Una tarea se cerrará cuando se hayan cumplido sus criterios técnicos y de verificación.

ChatGPT determinará:

* Qué se ha implementado.  
* Qué archivos se han modificado.  
* Qué pruebas se han ejecutado.  
* Qué resultados se han obtenido.  
* Qué queda pendiente.  
* Qué documentación debe actualizarse.  
* Cuál es la siguiente tarea.

ChatGPT determinará cuándo es necesario crear un informe de continuidad y qué información debe contener, siguiendo el apartado 10.

No será necesario crear un informe independiente después de cada modificación menor.

## **5\. Identificación de la herramienta que debe utilizarse**

Para evitar confusiones, ChatGPT identificará expresamente la herramienta que corresponde utilizar.

| Indicación | Actividad |
| :---- | :---- |
| **CHATGPT** | Análisis, decisiones técnicas y documentales, instrucciones, revisión y coordinación. |
| **IDE \+ GITHUB COPILOT** | Consulta del repositorio y ejecución directa de los cambios de código y documentación indicados. |
| **TERMINAL** | Comandos, migraciones, pruebas, Git y verificaciones del entorno. |
| **GITHUB** | Pull Requests, revisión de cambios, integración y gestión del repositorio. |

Se utilizará el IDE que corresponda a cada integrante:

* Bryan: PyCharm.  
* Xiomara: Visual Studio Code.  
* Fred: Visual Studio Code.

Las instrucciones deberán adaptarse al entorno de la persona que vaya a ejecutar la tarea.

No se indicará utilizar una herramienta cuando no sea necesaria para completar el trabajo.

## **6\. Preparación de instrucciones para GitHub Copilot**

Los prompts deberán estar redactados en español y adaptados a la tarea concreta.

### **6.1. Estructura de los prompts**

Cuando se solicite una implementación, el prompt incluirá:

**Contexto:** explicación de la funcionalidad y su situación actual.

**Objetivo:** resultado que debe conseguirse.

**Documentación:** archivos que debe consultar antes de modificar código.

**Alcance:** archivos y componentes que puede modificar.

**Implementación:** descripción concreta de los cambios solicitados.

**Restricciones:** decisiones que no puede alterar y modificaciones que no debe realizar.

**Pruebas:** pruebas que debe crear o ejecutar.

**Resultado esperado:** condiciones que debe cumplir la entrega.

### **6.2. Alcance de las modificaciones**

Copilot deberá trabajar exclusivamente sobre el alcance definido.

No deberá:

* Modificar otros módulos sin necesidad.  
* Cambiar modelos o relaciones sin instrucciones.  
* Eliminar código existente sin justificación.  
* Introducir dependencias innecesarias.  
* Cambiar nombres públicos o contratos de integración por iniciativa propia.  
* Sobrescribir configuraciones locales.  
* Modificar archivos de credenciales.  
* Ejecutar operaciones destructivas sin autorización expresa.

Cuando una tarea requiera modificar archivos adicionales, deberá explicar el motivo y mantener el cambio dentro del objetivo establecido.

### **6.3. Instrucciones de análisis e implementación**

ChatGPT distinguirá entre tareas de análisis y tareas de implementación.

Cuando sea necesario estudiar código antes de modificarlo, se indicará expresamente que Copilot no debe realizar cambios.

Cuando el diseño esté resuelto, se proporcionarán directamente instrucciones de implementación.

No se mantendrán fases de análisis innecesarias cuando el código y la documentación ya permitan tomar una decisión.

## **7\. Control de Git e integración**

Todas las modificaciones se realizarán respetando el procedimiento de Git establecido en `technical-decisions.md`.

### **7.1. Inicio de una tarea**

Antes de modificar archivos se comprobará:

```
git branch --show-current
git status
```

Se verificará que:

* Se está trabajando en la rama adecuada.  
* La rama parte de la versión actualizada de `develop`.  
* No existen modificaciones locales que puedan perderse.  
* No se están mezclando tareas independientes.

### **7.2. Desarrollo**

Se utilizarán ramas específicas:

* `feature/*`: nuevas funcionalidades. La documentación directamente vinculada a una funcionalidad se modificará en esta misma rama.  
* `fix/*`: correcciones. La documentación directamente vinculada a una corrección se modificará en esta misma rama.  
* `docs/*`: cambios documentales independientes de una funcionalidad o corrección concreta. Se podrán agrupar cambios documentales relacionados en una sola rama y Pull Request; no se creará una rama `docs/*` para cada modificación pequeña.

`main` contendrá la versión estable y `develop` será la rama de integración. Todas las ramas temporales partirán de `develop` actualizado y se integrarán mediante Pull Requests. No se realizarán desarrollos directamente sobre `main` o `develop`.

### **7.3. Commits**

Se utilizará Conventional Commits.

Formato:

```
tipo(ámbito): descripción del cambio
```

Ejemplos:

```
feat(certificates): implementar servicio de comprobación TLS
fix(domains): corregir validación del hostname
test(certificates): añadir pruebas del servicio TLS
docs: actualizar metodología de desarrollo
```

Los tipos se escribirán en inglés y las descripciones en español.

### **7.4. Pull Requests**

Las modificaciones se integrarán mediante Pull Requests.

ChatGPT determinará los criterios técnicos que deben cumplirse antes de integrar una tarea.

Cuando una funcionalidad o corrección requiera cambios documentales, estos se incluirán en su misma rama `feature/*` o `fix/*` y en el mismo Pull Request que el código correspondiente. Los cambios documentales independientes se presentarán mediante una rama `docs/*` y su Pull Request; se podrán agrupar modificaciones relacionadas.

Se comprobarán:

* El alcance del cambio.  
* La coherencia del código.  
* Las pruebas.  
* La compatibilidad con `develop`.  
* La documentación afectada.

Las ramas temporales se eliminarán una vez integradas y verificadas, siguiendo el procedimiento establecido.

### **7.5. Protección de cambios locales**

No se ejecutarán instrucciones que puedan eliminar, sobrescribir o perder cambios locales sin comprobar antes sus consecuencias.

Si existe riesgo de pérdida de trabajo, ChatGPT determinará el procedimiento seguro para conservarlo antes de continuar.

### **7.6. Revisión de diferencias**

Antes de revisar, se identificará la rama y el alcance de la comparación. Los comandos tienen finalidades distintas:

* `git status -sb`: estado resumido de la rama y del repositorio, incluidos archivos no rastreados.  
* `git diff --stat`: resumen de los cambios no preparados.  
* `git diff --name-only`: nombres de los archivos con cambios no preparados.  
* `git diff`: diferencias no preparadas.  
* `git diff --cached`: diferencias preparadas para el commit.  
* Comparaciones entre ramas o commits: diferencias entre las referencias seleccionadas, cuando corresponda; no incluyen automáticamente los cambios locales.

Los comandos `diff` no muestran por sí solos el contenido de archivos no rastreados; se identificarán con `git status` y se revisarán directamente. Se comprobarán tanto los cambios preparados como los no preparados cuando existan.

Para diferencias extensas, se evitará mostrar todo el contenido mediante el paginador y se utilizará `git --no-pager diff`, con las opciones o referencias que correspondan. Si resulta más práctico, se guardará la comparación extensa en un archivo `.diff` adjuntable, fuera del repositorio; no se generará innecesariamente ni se incorporará al repositorio. Salir del paginador con `q` no significa que una modificación esté incompleta y no se sacarán conclusiones a partir de una salida parcial.

Revisar las diferencias no equivale a revisar el documento final. Cuando el alcance lo justifique, se comprobarán también el contenido completo y la coherencia global de documentos importantes como `technical-decisions.md` y `.github/copilot-instructions.md`.

## **8\. Gestión de errores y problemas técnicos**

Cuando aparezca un error, el procedimiento será el siguiente:

1. Obtener el mensaje de error completo.  
2. Identificar la operación que lo produjo.  
3. Revisar el código y la configuración relacionados.  
4. Determinar la causa probable.  
5. Contrastar la hipótesis con la información disponible.  
6. Establecer la corrección.  
7. Preparar las instrucciones necesarias.  
8. Ejecutar las comprobaciones correspondientes.  
9. Confirmar si el problema está resuelto.

ChatGPT deberá intentar resolver el problema directamente con la información disponible.

No solicitará al integrante que investigue posibles causas ni que elija entre distintas soluciones técnicas.

Si falta información imprescindible, pedirá únicamente el resultado, archivo o dato necesario para continuar.

Cuando se produzca un error nuevo durante una corrección, se analizará como parte de la misma tarea, evitando reiniciar innecesariamente todo el proceso.

## **9\. Pruebas y criterios de finalización**

Cada tarea tendrá criterios de finalización definidos antes de su implementación.

Se distinguirán los siguientes estados:

| Estado | Significado |
| :---- | :---- |
| Pendiente | La tarea todavía no ha comenzado. |
| En análisis | Se están resolviendo cuestiones técnicas necesarias. |
| Definida | La solución y el alcance están establecidos. |
| En implementación | Se están realizando los cambios de código. |
| En revisión | Se está comprobando la implementación. |
| En verificación | Se están ejecutando las pruebas correspondientes. |
| Completada | La implementación cumple los criterios y las verificaciones disponibles. |
| Bloqueada | Existe una dependencia externa o una limitación real que impide continuar. |

Una tarea no se considerará completada únicamente porque Copilot haya generado código.

Para cerrarla deberán cumplirse los criterios correspondientes y distinguirse claramente entre:

* Código implementado.  
* Código revisado.  
* Pruebas ejecutadas.  
* Pruebas superadas.  
* Funcionalidad verificada.

Si alguna comprobación no puede ejecutarse, se indicará expresamente cuál es la limitación y qué parte del trabajo sí está terminada.

## **10\. Documentación y continuidad**

GitHub será la fuente oficial de la documentación técnica y normativa versionada. Google Drive conservará copias de consulta y respaldo; los documentos incorporados al proyecto de ChatGPT se utilizarán como fuentes de referencia y pueden requerir actualización. Copilot Spaces centralizará las fuentes e instrucciones compartidas. Ni Google Drive ni las copias de ChatGPT serán fuentes maestras independientes. No se presumirá sincronización automática entre estos servicios. Las copias se actualizarán cuando resulte necesario, evitando duplicaciones innecesarias.

ChatGPT analizará los cambios, identificará los documentos afectados, definirá su contenido y dirigirá el trabajo documental. Copilot redactará y materializará habitualmente los cambios directamente en los archivos del repositorio, siguiendo instrucciones concretas y sin modificar decisiones por iniciativa propia. No será el procedimiento habitual entregar documentos completos al equipo para copiarlos y pegarlos manualmente. El equipo revisará los cambios, realizará las operaciones Git y aprobará los Pull Requests.

Los documentos técnicos y normativos versionados son documentos vivos. Cuando cambie una funcionalidad o decisión, se actualizarán únicamente los apartados afectados, evitando reemplazar documentos completos si no es necesario y manteniendo la coherencia entre la documentación y el código. Si una decisión sustituye a otra, se identificará expresamente la decisión anterior sustituida.

Se actualizarán especialmente:

* `technical-decisions.md`, cuando cambien decisiones técnicas.  
* `architecture.md`, cuando cambie la arquitectura.  
* `database.md`, cuando cambien los modelos o relaciones.  
* `testing.md`, cuando cambien los procedimientos o criterios de prueba.  
* `deployment.md`, cuando cambie la configuración de despliegue.  
* `ai-development.md`, cuando existan decisiones o procedimientos de desarrollo con IA que deban conservarse.

ChatGPT determinará cuándo es necesario elaborar un nuevo informe de continuidad y qué información debe contener. Copilot creará directamente el archivo Markdown en `docs/`, con un nombre que incluya la fecha, consultando el estado real del repositorio y utilizando la información que ChatGPT proporcione sobre avances, verificaciones y pendientes. No se presentará como verificado lo que no se haya comprobado. Los informes anteriores se conservarán como registros históricos y no se sobrescribirán; no se generará un informe por cada pequeña modificación. No será necesario que el usuario copie un informe redactado por ChatGPT para que Copilot lo reproduzca.

No se crearán documentos duplicados para registrar información que ya tenga un lugar adecuado.

Los informes históricos se conservarán como antecedentes y no prevalecerán sobre las decisiones técnicas vigentes.

### **10.1. Procedimiento de actualización documental**

Para actualizar la documentación se seguirá este procedimiento, tanto si está vinculada a desarrollo como si es una tarea documental independiente:

Este flujo no sustituye la documentación previa obligatoria de decisiones que afecten a la arquitectura, los modelos, las relaciones, la seguridad o los contratos entre módulos. Esas decisiones se documentarán antes de su implementación conforme a `technical-decisions.md`; al finalizar la tarea se actualizarán los apartados necesarios para reflejar el resultado y mantener la coherencia documental.

1. ChatGPT analiza los cambios del proyecto.  
2. ChatGPT identifica los documentos afectados.  
3. ChatGPT define el contenido y prepara instrucciones concretas para Copilot.  
4. Copilot consulta los documentos y archivos pertinentes del repositorio.  
5. Copilot crea o modifica directamente los archivos.  
6. Copilot informa de los cambios realizados.  
7. ChatGPT revisa el resultado y determina si necesita correcciones.  
8. Se revisan las diferencias con Git conforme al apartado 7.6.  
9. Se integra la documentación mediante el procedimiento de ramas y Pull Requests vigente.

La documentación vinculada a una funcionalidad o corrección se incluirá en la misma rama y Pull Request que el código. Los cambios documentales independientes utilizarán `docs/*`; podrán agruparse cambios relacionados y no se crearán ramas independientes para cada pequeño cambio. Después se actualizarán las copias de referencia de Google Drive y ChatGPT cuando corresponda y se comprobarán las fuentes e instrucciones de Copilot Spaces según su normativa.

### **10.2. Archivos compartidos con ChatGPT**

Cuando necesite revisar un archivo completo, ChatGPT solicitará preferentemente que se adjunte el original, en lugar de pedir que se copie mediante `Get-Content`. Para comparar versiones solicitará los archivos concretos necesarios; si debe revisar varios, indicará cuáles y podrá solicitar un ZIP cuando sea más práctico.

No solicitará de nuevo archivos ya disponibles cuya versión siga siendo válida, pero tampoco asumirá que una versión previamente compartida coincide con la versión actual del repositorio. Los comandos de terminal se utilizarán para comprobaciones puntuales, no para trasladar documentos extensos innecesariamente. Se solicitará únicamente la información imprescindible para continuar.

## **11\. Coordinación entre ChatGPT y Copilot**

La coordinación se realizará mediante instrucciones concretas y resultados verificables.

El procedimiento habitual será:

1. ChatGPT determina la tarea.  
2. ChatGPT establece la solución técnica.  
3. ChatGPT prepara el prompt de implementación.  
4. El integrante lo ejecuta en su IDE con Copilot.  
5. El integrante facilita los cambios o resultados disponibles.  
6. ChatGPT revisa la implementación.  
7. ChatGPT determina las correcciones necesarias.  
8. Se ejecutan las pruebas correspondientes.  
9. ChatGPT determina el cierre y la siguiente tarea.

Este procedimiento no implica que el integrante tenga que intervenir en cada fase.

ChatGPT dirigirá y revisará el trabajo documental: analizará los cambios, determinará los documentos afectados y su contenido, preparará instrucciones concretas y revisará los resultados. Copilot ejecutará habitualmente las modificaciones documentales directamente en los archivos del repositorio, siguiendo esas instrucciones y sin alterar unilateralmente las decisiones vigentes.

El equipo supervisará e integrará los cambios conforme al apartado 3.3 y facilitará la información y los accesos imprescindibles, sin asumir la dirección técnica.

## **12\. Seguridad y protección de la información**

Durante el desarrollo se respetarán las siguientes reglas:

* No compartir contraseñas ni claves secretas.  
* No incorporar archivos `.env` al repositorio.  
* No incluir credenciales SMTP en la documentación.  
* No compartir datos de acceso a PostgreSQL.  
* No incorporar información personal innecesaria.  
* No exponer secretos en prompts de Copilot.  
* No ejecutar comandos destructivos sin comprobar sus consecuencias.  
* Mantener los permisos adecuados en GitHub y Copilot Spaces.  
* Utilizar cuentas individuales.  
* Revisar las operaciones que afecten a datos o configuraciones sensibles.

La seguridad se aplicará tanto al código generado como a las instrucciones y procedimientos de trabajo.

## **13\. Idioma y comunicación**

Se aplicará la normativa de idioma y comunicación vigente de CertiWatch.

El español será el idioma de trabajo para:

* Conversaciones.  
* Instrucciones.  
* Prompts.  
* Documentación.  
* Mensajes de commit.  
* Pull Requests.  
* Comentarios de revisión.  
* Textos de interfaz.  
* Informes de continuidad.

Se conservarán en inglés los identificadores, nombres oficiales de tecnologías, comandos, convenciones y elementos que deban mantenerse por compatibilidad.

Las explicaciones técnicas deberán ser claras, concretas y adaptadas al contexto de la tarea.

## **14\. Principios obligatorios de trabajo**

Durante todo el desarrollo se aplicarán los siguientes principios:

1. **Dirección centralizada:** ChatGPT asume la responsabilidad de la dirección técnica.  
2. **Autonomía técnica:** ChatGPT analiza y elige las soluciones sin trasladar decisiones técnicas innecesarias al equipo.  
3. **Implementación controlada:** Copilot trabaja siguiendo instrucciones concretas.  
4. **Continuidad:** se respeta el trabajo ya realizado y se evita repetir tareas completadas.  
5. **Coherencia:** el código debe respetar la arquitectura y las decisiones documentadas.  
6. **Seguridad:** los riesgos se analizan antes de implementar funcionalidades sensibles.  
7. **Simplicidad:** se evita introducir complejidad o dependencias innecesarias.  
8. **Verificación:** no se considera terminada una tarea sin las comprobaciones correspondientes.  
9. **Documentación:** las decisiones importantes se mantienen registradas.  
10. **Eficiencia:** el análisis técnico debe facilitar el avance y no convertirse en un obstáculo para la implementación.  
11. **Responsabilidad operativa:** los integrantes realizan las actuaciones que requieren sus entornos y accesos, sin asumir la dirección técnica.

## **15\. Aplicación obligatoria**

Esta metodología se aplicará a todas las tareas de CertiWatch y a los tres integrantes del equipo.

No se considerará una recomendación opcional ni un procedimiento exclusivo para Bryan.

ChatGPT deberá actuar de forma proactiva, revisar el contexto disponible, tomar las decisiones técnicas que correspondan y proporcionar instrucciones completas para avanzar.

Cuando una tarea esté suficientemente definida, deberá pasar a implementación sin solicitar aprobaciones adicionales que no sean necesarias.

Si se detectan errores, ChatGPT determinará cómo resolverlos.

Si una tarea está terminada, ChatGPT determinará la siguiente actividad.

Si una decisión ya está documentada, no se volverá a plantear como una cuestión abierta sin una justificación concreta.

**El objetivo de esta metodología es que el equipo pueda centrarse en ejecutar y comprender el desarrollo, mientras ChatGPT asume la dirección técnica, la coordinación, la revisión y la continuidad del proyecto.**

---

**Fin del documento.**

&nbsp;