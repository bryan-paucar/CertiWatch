# **Informe de coordinación y metodología de trabajo con ChatGPT y GitHub Copilot**

**Proyecto:** CertiWatch  
**Fecha:** 23 de diciembre de 2026  
**Ámbito de aplicación:** Bryan (aplicación específica) y resto del equipo (metodología recomendada).  
**Tipo de documento:** Criterios de dirección técnica y organización del desarrollo.

---

## **1\. Contexto y finalidad**

Durante la sesión del 23 de diciembre de 2026 se ha identificado la necesidad de mejorar la coordinación del desarrollo de CertiWatch, especialmente en lo relativo a la distribución del trabajo entre ChatGPT, GitHub Copilot y el desarrollador.

Esta metodología se establece inicialmente para **Bryan**, con el propósito de organizar y coordinar su trabajo durante el desarrollo de las funcionalidades que tiene asignadas.

No obstante, se considera conveniente que el resto de los integrantes del equipo adopten esta misma metodología, adaptándola a sus respectivas responsabilidades, herramientas y funcionalidades.

El objetivo es establecer una dinámica de trabajo común que permita saber qué debe hacerse, quién debe hacerlo, qué herramienta corresponde utilizar y cuándo se puede avanzar a la siguiente fase.

## **2\. Ámbito de aplicación**

### **2.1. Aplicación específica para Bryan**

La metodología se aplicará directamente al trabajo de Bryan, especialmente en las actividades relacionadas con:

* Gestión de dominios.  
* Comprobación de certificados TLS.  
* Procesamiento de la información de los certificados.  
* Historial de comprobaciones.  
* Pruebas del backend.

ChatGPT asumirá un papel activo en la coordinación de estas actividades, indicando cuándo corresponde realizar análisis técnico, cuándo utilizar PyCharm con GitHub Copilot y cuándo ejecutar comandos y pruebas.

### **2.2. Aplicación recomendada para el resto del equipo**

Se propone que Xiomara y Fred sigan la misma estructura de trabajo en sus respectivas áreas:

* **Xiomara:** frontend, dashboard, autenticación, formularios y pruebas de JavaScript.  
* **Fred:** notificaciones, correo electrónico, planificación de comprobaciones, deduplicación, pruebas E2E y apoyo al despliegue.

La metodología común permitirá mantener criterios similares de organización, implementación, revisión y verificación, sin modificar la distribución de responsabilidades establecida para el proyecto.

Su adopción por parte del resto del equipo deberá coordinarse entre sus integrantes.

## **3\. Distribución de responsabilidades**

### **3.1. ChatGPT: dirección técnica y acompañamiento**

Para el trabajo de Bryan, ChatGPT será responsable de:

* Consultar la documentación del proyecto.  
* Revisar el estado del desarrollo y las tareas pendientes.  
* Determinar la siguiente actividad.  
* Establecer los criterios técnicos necesarios.  
* Preparar instrucciones y prompts para GitHub Copilot.  
* Indicar expresamente cuándo comenzar la implementación.  
* Revisar el código generado.  
* Orientar la resolución de errores.  
* Indicar las pruebas y verificaciones necesarias.  
* Ayudar a documentar los resultados.

Se recomienda aplicar estas mismas responsabilidades de acompañamiento a las tareas del resto del equipo cuando utilicen ChatGPT como apoyo técnico.

### **3.2. GitHub Copilot: asistencia en la implementación**

Se utilizará como herramienta de asistencia a la programación dentro del entorno de desarrollo correspondiente.

Sus funciones incluirán:

* Analizar el código existente.  
* Consultar las instrucciones y documentación indicadas.  
* Proponer e implementar modificaciones.  
* Crear modelos, servicios, vistas y pruebas.  
* Explicar el funcionamiento del código.  
* Detectar errores y proponer correcciones.

El código generado deberá revisarse y verificarse antes de integrarlo.

### **3.3. Desarrolladores: ejecución, supervisión y comprensión**

Cada integrante será responsable de:

* Seguir las instrucciones de su tarea.  
* Utilizar las herramientas de desarrollo correspondientes.  
* Revisar las propuestas de código.  
* Ejecutar comandos y pruebas.  
* Comunicar resultados y errores.  
* Comprender las funcionalidades implementadas.  
* Participar en las decisiones y validar los cambios.

## **4\. Metodología de trabajo**

Cada tarea seguirá estas siete fases:

1. **Revisión del estado:** consultar documentación, informes, código y tareas pendientes.  
2. **Determinación de la tarea:** identificar qué debe hacerse y qué resultado se espera.  
3. **Preparación técnica:** resolver las decisiones necesarias y respetar las ya documentadas.  
4. **Implementación:** pasar expresamente a PyCharm y GitHub Copilot cuando la tarea esté definida.  
5. **Revisión:** analizar el código generado y comprobar su coherencia.  
6. **Verificación:** ejecutar pruebas y comprobar los resultados.  
7. **Cierre y continuidad:** documentar lo realizado y determinar la siguiente actividad.

## **5\. Identificación de la herramienta que corresponde utilizar**

Para evitar incertidumbres, ChatGPT deberá indicar expresamente la fase de trabajo:

| Indicación | Actividad |
| :---- | :---- |
| **CHATGPT** | Análisis, documentación y decisiones técnicas. |
| **PYCHARM \+ GITHUB COPILOT** | Implementación y modificación del código. |
| **TERMINAL** | Comandos, migraciones, pruebas y verificaciones. |

Este criterio se aplicará directamente a Bryan y se propone como referencia común para el resto del equipo.

## **6\. Situación actual de Bryan**

En el momento de establecer esta metodología:

* La rama activa es `feature/tls-certificate-check`.  
* Se creó a partir de `develop`, que estaba actualizada.  
* El árbol de trabajo estaba limpio.  
* El modelo `Domain` ya está implementado.  
* La aplicación `certificates` tiene pendiente la implementación de sus modelos principales.  
* Se ha preparado una primera instrucción para GitHub Copilot destinada a analizar el diseño de `Certificate` y `CertificateCheck`, sin modificar archivos.

**Siguiente paso:** continuar el análisis mediante GitHub Copilot en PyCharm y, una vez validado, comenzar la implementación de los modelos y la funcionalidad TLS.

## **7\. Compromisos de coordinación**

Para Bryan, ChatGPT deberá:

1. Orientar activamente el desarrollo.  
2. Indicar cuándo debe utilizarse GitHub Copilot.  
3. Evitar análisis innecesarios cuando ya se pueda implementar.  
4. Identificar claramente los archivos afectados.  
5. Revisar las modificaciones antes de validarlas.  
6. No dar por terminada una tarea sin verificarla.  
7. Mantener la documentación de continuidad actualizada.

Se recomienda que el resto del equipo adopte estos mismos compromisos en sus respectivas áreas.

## **8\. Conclusión**

Esta metodología se establece específicamente para organizar y coordinar el trabajo de Bryan en CertiWatch, sin alterar la distribución de responsabilidades del equipo.

Al mismo tiempo, se propone como modelo de trabajo para Xiomara y Fred, con el fin de conseguir una forma de desarrollo homogénea, coordinada y verificable.

**Criterio fundamental: cada integrante debe conocer qué tarea debe realizar, cuándo debe realizarla, qué herramienta debe utilizar y cómo comprobar que el resultado es correcto.**

La coordinación técnica deberá facilitar el avance del proyecto, no convertirse en una fase de análisis permanente que retrase la implementación.

&nbsp;