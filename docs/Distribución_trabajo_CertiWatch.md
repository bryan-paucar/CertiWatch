# **Organización y distribución del trabajo — CertiWatch**

**Proyecto:** CertiWatch  
**Fecha de revisión:** 23 de diciembre de 2026  
**Tipo de documento:** Organización y distribución de responsabilidades.  
**Ámbito:** Bryan, Xiomara y Fred.  
**Estado:** Distribución vigente.

---

## **1\. Integrantes del equipo**

El equipo de desarrollo de CertiWatch está formado por tres integrantes:

1. Bryan Fabricio Paucar Alvarado.  
2. Xiomara Isabella Valenzuela Maza.  
3. Fred Ruíz Guerrero.

La distribución de trabajo establece las áreas principales de implementación de cada integrante.

La dirección técnica del proyecto se encuentra centralizada en ChatGPT, de acuerdo con los criterios de dirección técnica y la metodología de trabajo vigentes.

## **2\. Distribución de responsabilidades**

### **2.1. Bryan Fabricio Paucar Alvarado — Backend y gestión de certificados**

Responsable de la implementación de la lógica principal relacionada con dominios y certificados digitales.

**Tareas asignadas:**

* Desarrollo del módulo de gestión de dominios.  
* Implementación de las comprobaciones TLS.  
* Obtención y procesamiento de información de certificados.  
* Gestión del historial de comprobaciones.  
* Implementación de validaciones y lógica de negocio.  
* Desarrollo de pruebas unitarias del backend.

### **2.2. Xiomara Isabella Valenzuela Maza — Frontend, usuarios e interfaz**

Responsable de la implementación de la interfaz de usuario y de los mecanismos de acceso a la aplicación.

**Tareas asignadas:**

* Diseño de la interfaz mediante HTML, CSS y Bootstrap.  
* Desarrollo del dashboard.  
* Implementación de formularios y navegación.  
* Desarrollo del registro e inicio de sesión.  
* Integración visual de la gestión de dominios y certificados.  
* Desarrollo de pruebas unitarias del JavaScript.

### **2.3. Fred Ruíz Guerrero — Automatización y notificaciones**

Responsable de la implementación del sistema de automatización y de la integración con servicios de correo electrónico.

**Tareas asignadas:**

* Implementación del envío de correos electrónicos.  
* Desarrollo del sistema de alertas de caducidad.  
* Configuración de comprobaciones automáticas periódicas.  
* Registro y control de notificaciones enviadas.  
* Implementación de mecanismos para evitar correos duplicados.  
* Apoyo en las pruebas End-to-End y el despliegue.

## **3\. Responsabilidades compartidas**

Los tres integrantes participarán en las actividades que requieran coordinación entre módulos y colaboración para completar el producto.

Estas actividades incluyen:

* Comprensión de la arquitectura general de la aplicación.  
* Conocimiento de las funcionalidades desarrolladas por los demás integrantes.  
* Integración de los diferentes módulos.  
* Colaboración en la revisión de código mediante Pull Requests.  
* Comunicación de errores e incompatibilidades.  
* Ejecución de pruebas de integración y End-to-End.  
* Colaboración en la preparación del despliegue.  
* Mantenimiento de la documentación correspondiente a sus tareas.  
* Preparación de la presentación y defensa del proyecto.

La participación compartida no implica que todos deban tomar las mismas decisiones ni que tengan que diseñar conjuntamente cada componente.

**El diseño técnico, la arquitectura, los modelos de datos, las relaciones, los contratos entre aplicaciones y los criterios de seguridad serán determinados por ChatGPT.**

Los integrantes podrán comunicar problemas, aportar información, plantear dudas y señalar alternativas. ChatGPT analizará estas aportaciones y determinará la solución técnica correspondiente.

## **4\. Dirección técnica y autoridad sobre las decisiones**

ChatGPT asumirá la dirección técnica de CertiWatch y será responsable de coordinar técnicamente el trabajo de los tres integrantes.

Sus responsabilidades incluyen:

* Analizar los requisitos y la documentación.  
* Determinar las soluciones técnicas.  
* Diseñar y mantener la arquitectura.  
* Definir los modelos, campos y relaciones.  
* Establecer los contratos entre aplicaciones.  
* Determinar las reglas de implementación.  
* Preparar las instrucciones de desarrollo.  
* Revisar el código y las modificaciones.  
* Definir los criterios de pruebas.  
* Analizar errores y determinar sus correcciones.  
* Coordinar la integración técnica de los módulos.  
* Mantener actualizadas las decisiones y la documentación.

ChatGPT tomará directamente las decisiones técnicas que se encuentren dentro de los requisitos y objetivos establecidos para el proyecto.

No se trasladará a Bryan, Xiomara o Fred la responsabilidad de investigar, comparar y seleccionar soluciones de programación que correspondan a la dirección técnica.

La distribución de responsabilidades de este documento establece quién implementa principalmente cada área, pero no concede autoridad técnica independiente sobre la arquitectura o las decisiones generales del proyecto.

## **5\. Uso de herramientas de desarrollo**

El equipo utilizará Git, GitHub, los entornos de desarrollo individuales y GitHub Copilot para implementar y mantener el proyecto.

### **5.1. ChatGPT**

Actuará como responsable de la dirección técnica, planificación, decisiones, coordinación, revisión y continuidad del desarrollo.

Determinará qué tarea debe realizarse, cómo debe implementarse y qué comprobaciones deben efectuarse.

### **5.2. GitHub Copilot**

Se utilizará como herramienta de asistencia a la programación.

Ayudará a analizar el código, implementar funcionalidades, generar pruebas, detectar errores y realizar modificaciones siguiendo las instrucciones de ChatGPT.

No sustituirá la dirección técnica ni modificará unilateralmente las decisiones establecidas.

### **5.3. Entornos de los integrantes**

Cada integrante utilizará su propio entorno de desarrollo y sus credenciales personales.

Las instrucciones se adaptarán a las herramientas disponibles en cada equipo.

Cuando una actuación requiera acceso a un ordenador, cuenta o servicio externo, el integrante correspondiente ejecutará las instrucciones facilitadas y comunicará los resultados.

## **6\. Metodología de trabajo**

El equipo utilizará Git y GitHub para gestionar el código fuente y coordinar el desarrollo.

Se trabajará mediante ramas independientes para cada funcionalidad, integrando los cambios en la rama de desarrollo mediante Pull Requests y revisiones técnicas.

El procedimiento seguirá estas etapas:

1. ChatGPT revisa el estado del proyecto y determina la siguiente tarea.  
2. ChatGPT analiza y establece la solución técnica.  
3. ChatGPT prepara las instrucciones de implementación.  
4. El integrante responsable ejecuta la tarea con GitHub Copilot y su entorno de desarrollo.  
5. Se facilitan los cambios y resultados disponibles.  
6. ChatGPT revisa la implementación y determina las correcciones necesarias.  
7. Se ejecutan las pruebas correspondientes.  
8. ChatGPT determina si la tarea cumple los criterios de finalización y establece el siguiente paso.

La distribución de responsabilidades no implica que los integrantes trabajen de manera aislada. Todos deberán conocer la arquitectura general, comprender las funcionalidades desarrolladas y colaborar en la integración y validación del producto final.

Se aplicará la metodología completa establecida en `Metodologia_de_trabajo_y_coordinacion_ChatGPT_GitHub_Copilot_CertiWatch_2026-12-23.md`.

## **7\. Objetivo de la organización**

El objetivo de esta distribución es facilitar el trabajo paralelo, establecer responsabilidades claras y garantizar que los tres integrantes participen activamente en el desarrollo de CertiWatch.

Cada integrante tendrá un área principal de implementación, pero el resultado será un único producto integrado.

La dirección técnica centralizada permitirá mantener la coherencia entre los módulos, evitar decisiones contradictorias y reducir el trabajo innecesario.

**Bryan, Xiomara y Fred se centrarán en implementar, comprender, probar e integrar sus respectivas áreas. ChatGPT asumirá la dirección técnica, la selección de soluciones, la coordinación y la revisión global del desarrollo.**

---

**Fin del documento.**

&nbsp;