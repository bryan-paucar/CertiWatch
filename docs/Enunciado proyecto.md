# **Trabajo 2: Aplicación Vibe Coding para Administración de Sistemas**

**Fecha de presentación y entrega final:** 12 de enero  
**Modalidad:** Equipos de 3 personas

---

## **Objetivo General**

Diseñar, construir y desplegar una aplicación web funcional y de utilidad real para un Administrador de Sistemas (SysAdmin) mediante un flujo de trabajo de vibe coding asistido por herramientas de IA (como GitHub Copilot, Cursor, Windsurf, Antigravity u otras equivalentes).

El proyecto deberá contar con persistencia en PostgreSQL, sistema de autenticación, pruebas automatizadas (unitarias en cliente y servidor, y *end-to-end* con Playwright, Cypress o similar), documentación técnica en Markdown dentro del repositorio y un despliegue en producción en plataformas cloud (como Render, Vercel, Netlify, Railway u otras equivalentes).

---

## **1\. Enfoque y Ejemplos de Aplicaciones**

Cada equipo de 3 integrantes deberá proponer una aplicación que resuelva un problema concreto o facilite tareas habituales en la administración de sistemas, infraestructura, redes o seguridad.

**Ejemplos orientativos** (los grupos pueden plantear otros con utilidad equivalente):

* **Gestor de inventarios y activos IT:** Control de servidores, máquinas virtuales, licencias, certificados TLS/SSL y fechas de caducidad.  
* **Panel de mantenimiento y ventanas de cambio (*Change Management*):** Planificación de paradas, *runbooks* operativos, listas de comprobación previas/posteriores y registro de incidencias.  
* **Monitorización y alertas de servicios / endpoints:** Seguimiento de estado HTTP/TCP, latencias, *webhooks* de notificación y trazabilidad de caídas.  
* **Gestor de configuración o *snippets* de infraestructura:** Repositorio seguro y categorizado de scripts Bash/PowerShell/Ansible, reglas de *firewall* o plantillas de configuración con control de versiones lógico.  
* **Portal de auditoría y accesos:** Registro de revisiones de permisos, inventarios de usuarios/equipos y seguimiento de acciones correctoras.

---

## **2\. Requisitos Técnicos Mínimos**

La aplicación debe cumplir obligatoriamente con los siguientes requisitos:

1. **Vibe Coding con IA:** Desarrollo apoyado en asistentes o entornos de programación asistida por IA (GitHub Copilot, Cursor, Windsurf, Antigravity, etc.), manteniendo criterio técnico y comprensión completa del código generado.  
2. **Base de Datos PostgreSQL:** Persistencia relacional en PostgreSQL con esquema estructurado, relaciones definidas y gestión segura de conexiones.  
3. **Autenticación:** Sistema de registro/inicio de sesión y protección de rutas o recursos sensibles según corresponda.  
4. **Pruebas Automatizadas:**  
   1. Tests unitarios en cliente (por ejemplo, lógica de componentes, validadores, helpers o estado).  
   2. Tests unitarios en servidor (por ejemplo, servicios, controladores, repositorios o validaciones de negocio).  
   3. Pruebas *End-to-End* (E2E) con Playwright, Cypress u otra herramienta equivalente sobre flujos críticos de la aplicación.  
5. **Documentación en Markdown (`.md`):** El repositorio debe incluir ficheros Markdown claros y actualizados con, al menos:  
   1. Arquitectura del sistema y stack tecnológico.  
   2. Especificación funcional y técnica (modelos de datos, endpoints/rutas, variables de entorno y pasos de ejecución local y despliegue).  
6. **Despliegue en Producción:** Aplicación accesible en una URL pública desplegada en servicios como Render, Vercel, Netlify u otras plataformas compatibles (incluyendo la conexión con su base de datos).

---

## **3\. Punto Adicional Obligatorio (A Elegir Uno por Grupo)**

Además de los requisitos mínimos, cada grupo deberá implementar uno de los siguientes módulos adicionales:

1. **Autenticación con terceros (OAuth / SSO):** Inicio de sesión mediante proveedores externos como Google, GitHub, Facebook u otros compatibles.  
2. **IA interna en la aplicación:** Funcionalidades integradas de IA útiles para el flujo de trabajo (por ejemplo, asistente/chatbot técnico, resumen de logs o incidencias, generación/explicación de comandos o diagnósticos guiados).  
3. **Integración con correo electrónico:** Envío automatizado de correos transaccionales (por ejemplo, avisos de caducidad de certificados, alertas de estado, confirmaciones o resúmenes periódicos).  
4. **Automatización de *runbooks* / *webhooks* salientes o exportación de informes técnicos:** Disparo de *webhooks* firmados ante eventos del sistema o generación de reportes descargables (CSV/JSON/Markdown/PDF) de auditoría o estado de infraestructura.  
5. **Otra consensuada con el profesor.**

---

## **4\. Entregables**

Antes de la fecha límite (12 de enero), cada grupo deberá entregar:

1. **URL del repositorio público (o accesible para evaluación) en GitHub**, con el código fuente, los tests, la documentación `.md` y un `.env.example` (nunca secretos reales).  
2. **URL pública de despliegue** de la aplicación en funcionamiento.  
3. **Ficha de registro del proyecto** (en este documento).

---

## **5\. Exposición Oral y Criterios de Evaluación**

La defensa del proyecto se realizará el 12 de enero.

En la exposición se evaluará tanto el resultado final como el dominio técnico del equipo sobre lo construido. No podrá obtenerse una calificación positiva si durante la defensa no se demuestra comprensión y autoría técnica suficiente sobre la aplicación.

**Aspectos que se valorarán en la exposición:**

1. **Proceso de creación y *vibe coding*:** Cómo se planteó el desarrollo con herramientas de IA, qué *prompts* o iteraciones resultaron clave y cómo se validó o corrigió el código generado.  
2. **Utilidad real para un SysAdmin y complejidad de la aplicación:** Relevancia práctica del caso de uso, profundidad funcional y resolución de problemas reales.  
3. **Arquitectura y ejecución local:** Explicación de capas/módulos, flujo de datos y puesta en marcha en entorno local.  
4. **Estructura de la base de datos (PostgreSQL):** Tablas, relaciones, claves, restricciones e índices relevantes.  
5. **Fichero `.env` y variables de entorno:** Función de cada variable, separación entre desarrollo y producción y buenas prácticas de seguridad.  
6. **Proceso de despliegue:** Configuración del entorno en la plataforma elegida, variables, *build* y conexión a base de datos.  
7. **Comprobación y calidad de los tests:** Ejecución en directo o demostración verificable de que los tests pasan, número de pruebas y calidad/cobertura real de los casos críticos.  
8. **Refactorizaciones, mantenimiento y mejora futura:** Cambios realizados para limpiar o mejorar el código y plan realista de evolución y mantenimiento.  
9. **Punto adicional seleccionado:** Funcionamiento efectivo y utilidad real del extra elegido por el grupo.

---

## **6\. Ficha de Registro del Proyecto**

**Entrega hasta el 12 de enero**

### **Ficha de Entrega del Proyecto**

* **Nombre del Grupo / Proyecto:** `[Nombre del equipo]`  
* **Integrantes del Grupo:**  
  * `[Nombre y Apellidos del alumno 1]`  
  * `[Nombre y Apellidos del alumno 2]`  
  * `[Nombre y Apellidos del alumno 3]`  
* **Punto adicional elegido:**  
* **URL del Repositorio de GitHub:**  
* **URL de la Web:**

&nbsp;

&nbsp;