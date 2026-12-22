# **Normativa de idioma y comunicación de CertiWatch**

**Fecha:** 21 de diciembre de 2026
**Proyecto:** CertiWatch
**Tipo de documento:** Normativa de comunicación, documentación y control de versiones

---

## **1\. Objetivo**

Este documento establece el idioma que deberá utilizarse en todas las comunicaciones, documentos y elementos de trabajo relacionados con el desarrollo de CertiWatch.

Su finalidad es mantener una comunicación uniforme, facilitar la comprensión de todos los integrantes y evitar el uso innecesario de otros idiomas.

## **2\. Idioma obligatorio**

El español será el idioma de trabajo obligatorio de CertiWatch.

Esta norma deberá ser respetada por todos los integrantes del equipo y por cualquier asistente de inteligencia artificial que participe en el desarrollo.

No se utilizará el inglés por defecto para redactar textos que puedan expresarse correctamente en español.

## **3\. Elementos que deberán redactarse en español**

La obligación de utilizar español se aplicará a los siguientes elementos:

### **3.1. Git y GitHub**

Todos los mensajes y descripciones relacionados con el control de versiones deberán redactarse en español.

Esto incluye:

* Mensajes de commits.
* Títulos de Pull Requests.
* Descripciones de Pull Requests.
* Títulos y descripciones de Issues.
* Comentarios en revisiones de código.
* Mensajes de revisión y aprobación.
* Descripciones de tareas.
* Etiquetas y comunicaciones relacionadas con el desarrollo.

### **3.2. Documentación del proyecto**

Todos los documentos redactados por el equipo deberán estar en español.

Esto incluye:

* README.md.
* Documentación técnica.
* Documentación funcional.
* Informes de desarrollo.
* Instrucciones de instalación.
* Manuales de usuario.
* Documentación de arquitectura.
* Documentación de pruebas.
* Documentación de despliegue.
* Registro de decisiones técnicas.

Los nuevos nombres de archivos de documentación también deberán utilizar español cuando resulte razonable y no interfiera con convenciones técnicas establecidas.

### **3.3. Comunicación entre integrantes**

Las explicaciones, instrucciones, comentarios y comunicaciones relacionadas con CertiWatch deberán redactarse en español.

Esto se aplicará tanto a la comunicación entre Bryan, Xiomara y Fred como a las instrucciones proporcionadas mediante herramientas de inteligencia artificial.

### **3.4. Interfaz de la aplicación**

Todos los textos visibles para los usuarios de CertiWatch deberán estar en español.

Por ejemplo:

* Títulos de páginas.
* Menús de navegación.
* Botones.
* Formularios.
* Mensajes de validación.
* Mensajes de error.
* Mensajes de confirmación.
* Notificaciones.
* Correos electrónicos.
* Etiquetas y descripciones.

No deberán aparecer textos en inglés en la interfaz por utilizar valores predeterminados de alguna biblioteca o herramienta, siempre que puedan adaptarse correctamente.

## **4\. Excepciones técnicas**

La obligación de utilizar español no implica traducir elementos cuyo nombre deba mantenerse por razones técnicas o de compatibilidad.

Se conservarán en inglés:

* Nombres oficiales de tecnologías y frameworks.
* Nombres de bibliotecas.
* Identificadores de Python y Django.
* Nombres de clases, funciones y variables del código.
* Nombres de modelos y campos establecidos en la arquitectura.
* Variables de entorno.
* Comandos de terminal.
* Rutas y estructuras exigidas por las herramientas.
* Nombres oficiales de protocolos y estándares.
* Valores internos de los estados de la aplicación cuando formen parte de contratos técnicos.

Por ejemplo, se mantendrán nombres como `CertificateCheck`, `NotificationConfig`, `ForeignKey`, `DEBUG` y `pytest`.

Cuando sea necesario explicar estos elementos, la explicación deberá redactarse en español.

## **5\. Convenciones de commits**

CertiWatch utilizará la convención **Conventional Commits** para redactar los mensajes de Git.

Esta convención establece una estructura uniforme que permite identificar rápidamente la naturaleza de cada cambio y facilita el mantenimiento del historial del repositorio.

### **5.1. Formato obligatorio**

Los mensajes seguirán esta estructura:

```
tipo(ámbito): descripción del cambio
```

Sus componentes serán:

* **Tipo:** clasificación del cambio. Se utilizarán los tipos oficiales en inglés de Conventional Commits.
* **Ámbito:** módulo o área afectada. Será opcional y se utilizará cuando aporte claridad.
* **Descripción:** explicación breve y concreta del cambio, redactada en español.

### **5.2. Tipos de commit**

Se utilizarán preferentemente los siguientes tipos:

| Tipo | Finalidad |
| :---- | :---- |
| `feat` | Incorporar una nueva funcionalidad. |
| `fix` | Corregir un error. |
| `test` | Añadir o modificar pruebas automatizadas. |
| `docs` | Modificar documentación. |
| `refactor` | Mejorar la estructura interna del código sin cambiar su comportamiento funcional. |
| `style` | Realizar cambios de formato o estilo que no afecten al funcionamiento. |
| `perf` | Mejorar el rendimiento. |
| `build` | Modificar dependencias o herramientas de construcción. |
| `ci` | Modificar procesos de integración continua. |
| `chore` | Realizar tareas generales de mantenimiento. |

Cuando un cambio afecte a varios ámbitos, se elegirá el ámbito principal o se omitirá.

### **5.3. Idioma de los mensajes**

Se establece la siguiente distinción:

* Los tipos (`feat`, `fix`, `test`, `docs`, etc.) se escribirán en inglés porque forman parte de la convención técnica.
* Los ámbitos podrán utilizar los identificadores oficiales de las aplicaciones Django, como `domains`, `accounts`, `certificates` y `notifications`.
* Las descripciones se redactarán obligatoriamente en español.

Esta excepción no modifica la obligación general de utilizar español en las comunicaciones y documentación del proyecto.

### **5.4. Ejemplos**

```
feat(domains): añadir modelo de dominios y sus pruebas
fix(auth): corregir la validación del inicio de sesión
test(domains): ampliar las pruebas de validación
docs: actualizar las decisiones técnicas
refactor(notifications): simplificar el servicio de correo
build: actualizar las dependencias del proyecto
```

### **5.5. Cambios incompatibles**

Cuando un cambio introduzca una modificación incompatible con una versión anterior, se podrá indicar mediante `!` después del tipo o ámbito.

Ejemplo:

```
feat(api)!: modificar el contrato de respuesta
```

También podrá utilizarse un pie de mensaje `BREAKING CHANGE:` para explicar las consecuencias de la modificación.

### **5.6. Reglas generales**

1. Los mensajes deberán describir el cambio realmente realizado.
2. Se evitarán mensajes genéricos como `cambios`, `actualizaciones` o `correcciones varias`.
3. Cada commit deberá representar un conjunto coherente de modificaciones.
4. Se evitará mezclar cambios funcionales y documentales independientes en un mismo commit.
5. Los asistentes de inteligencia artificial deberán utilizar esta convención al proponer mensajes de commit.
6. No se utilizarán los antiguos prefijos en español (`funcionalidad:`, `correccion:`, `pruebas:`, etc.) como sustitutos de los tipos de Conventional Commits.

La convención será aplicable a todos los integrantes y ramas del repositorio CertiWatch.

## **6\. Responsabilidades de los asistentes de inteligencia artificial**

Cualquier asistente de IA que participe en CertiWatch deberá respetar esta normativa.

En particular:

1. Todos los ejemplos de commits deberán estar en español.
2. Los títulos y descripciones de Pull Requests se redactarán en español.
3. Las instrucciones de Git y GitHub deberán proporcionarse en español.
4. Los informes y documentos se entregarán en español.
5. Los ejemplos de documentación utilizarán español.
6. Los textos de interfaz y los mensajes destinados al usuario estarán en español.
7. No se introducirán expresiones en inglés por comodidad o por utilizar ejemplos predeterminados.
8. Cuando sea necesario utilizar un término técnico en inglés, se conservará su denominación oficial y se explicará en español cuando corresponda.

Esta obligación se aplicará a todas las conversaciones y tareas relacionadas con CertiWatch, independientemente de cuál de los tres integrantes esté utilizando el asistente.

## **7\. Aplicación durante el desarrollo**

Esta normativa será de aplicación durante todas las fases del proyecto:

* Análisis y diseño.
* Configuración del proyecto.
* Desarrollo del backend.
* Desarrollo del frontend.
* Automatización y notificaciones.
* Pruebas.
* Integración mediante Git y GitHub.
* Despliegue.
* Documentación.
* Mantenimiento.

Los nuevos cambios deberán respetar este criterio.

Si se detecta contenido nuevo redactado en inglés sin justificación técnica, deberá corregirse para mantener la uniformidad del proyecto.

## **8\. Criterio general**

El español será el idioma predeterminado y obligatorio de CertiWatch para toda comunicación humana y documentación del proyecto.

El inglés se reservará para identificadores, nombres oficiales, convenciones técnicas y elementos cuya traducción pueda provocar incompatibilidades o confusiones.

La prioridad será que Bryan, Xiomara y Fred puedan comprender perfectamente los cambios, las instrucciones y la documentación sin necesitar conocimientos de inglés para interpretar las comunicaciones del proyecto.

---

**Fin del documento.**

&nbsp;