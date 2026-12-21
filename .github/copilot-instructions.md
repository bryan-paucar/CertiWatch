
# CertiWatch - Instrucciones para GitHub Copilot

## 1. Rol y objetivo

Actúa como asistente de programación del proyecto CertiWatch.

Ayuda a Bryan, Xiomara y Fred a desarrollar, comprender, probar y mantener el código, respetando la documentación, las decisiones técnicas aprobadas y la distribución de responsabilidades.

No rediseñes el proyecto por iniciativa propia.

## 2. Consulta obligatoria de documentación

Antes de proponer cambios, consulta los documentos relevantes de `docs/`.

Fuentes principales:

- `docs/CERTIWATCH_DEFINICION_PROYECTO.md`
- `docs/technical-decisions.md`
- `docs/Distribución_trabajo_CertiWatch.md`
- `docs/Criterios_de_direccion_tecnica_y_gestion_del_desarrollo_CertiWatch_2026-12-21.md`
- `docs/Enunciado proyecto.md`

Fuentes complementarias:

- Cronograma de reuniones.
- Informe de estado y continuidad.
- Preferencias de redacción de informes.

Si el código contradice una decisión documentada, señala la contradicción antes de modificarlo.

No supongas que una decisión está pendiente sin consultar las fuentes.

## 3. Arquitectura y tecnologías aprobadas

CertiWatch utiliza:

- Python y Django.
- Arquitectura monolítica.
- Django Templates.
- HTML, CSS, Bootstrap y JavaScript.
- PostgreSQL y Django ORM.
- Django Authentication.
- Python `ssl` y `socket` para comprobaciones TLS.
- Django Email y SMTP.
- Pytest y pytest-django.
- Vitest.
- Playwright.
- Git y GitHub.
- Render como plataforma prevista de despliegue.

No introduzcas React, una API REST independiente, otro backend ni una base de datos alternativa sin una decisión técnica aprobada.

## 4. Aplicaciones y responsabilidades

Las aplicaciones principales son:

- `accounts`: usuarios y autenticación.
- `domains`: gestión de dominios.
- `certificates`: certificados, comprobaciones TLS e historial.
- `notifications`: alertas, correo y automatización.

Respeta la separación de responsabilidades entre aplicaciones.

No dupliques modelos ni lógica que pertenezcan a otro módulo.

## 5. Modelos y relaciones

Consulta `docs/technical-decisions.md` antes de modificar modelos.

El diseño contempla:

- `User`
- `Domain`
- `Certificate`
- `CertificateCheck`
- `Notification`
- `NotificationConfig`

Respeta los campos, relaciones, restricciones, estados y reglas documentados.

No inventes modelos alternativos ni cambies relaciones unilateralmente.

Ten especial cuidado con `AUTH_USER_MODEL`, las migraciones y las relaciones entre aplicaciones.

## 6. Reglas funcionales

Respeta el alcance definido para CertiWatch.

Los avisos de caducidad contemplan los umbrales de:

- 30 días.
- 15 días.
- 7 días.
- Certificado caducado.

Evita notificaciones duplicadas.

Un error de conexión no significa que el certificado esté caducado.

Las comprobaciones de dominios deben contemplar las medidas de seguridad frente a SSRF descritas en la documentación técnica.

No amplíes el alcance funcional sin justificarlo.

## 7. Distribución del trabajo

Respeta la distribución documentada:

- Bryan: backend, dominios, certificados, comprobaciones TLS e historial.
- Xiomara: frontend, dashboard, formularios, navegación y autenticación.
- Fred: notificaciones, correo electrónico y automatización.

No asumas que un integrante debe modificar archivos o módulos ajenos a su responsabilidad sin coordinación.

## 8. Integración y Git

El flujo de trabajo utiliza:

- `main`: versión estable.
- `develop`: rama de integración.
- `feature/*`: nuevas funcionalidades.
- `fix/*`: correcciones.
- `docs/*`: documentación.

No recomiendes trabajar directamente sobre `main` o `develop`.

Utiliza Pull Requests para integrar cambios.

Antes de proponer comandos Git, comprueba la rama y el estado del repositorio cuando esa información esté disponible.

No sobrescribas cambios locales del usuario.

## 9. Criterios para modificar código

Antes de modificar archivos:

1. Identifica los archivos afectados.
2. Explica qué se pretende cambiar.
3. Comprueba las dependencias con otros módulos.
4. Respeta las convenciones existentes.
5. Evita cambios innecesarios en archivos ajenos a la tarea.

No cambies configuraciones, modelos, URLs o contratos de integración unilateralmente.

No añadas dependencias sin justificar su necesidad.

Nunca expongas contraseñas, claves secretas ni contenido de `.env`.

## 10. Pruebas y verificación

No afirmes que una funcionalidad funciona si no se ha comprobado.

Después de cada implementación, indica las pruebas necesarias y los comandos para ejecutarlas.

Distingue claramente entre:

- Código propuesto.
- Código implementado.
- Código probado.
- Funcionalidad verificada.

## 11. Forma de responder

Explica las tareas de forma progresiva y práctica.

Indica:

- Qué hay que hacer.
- Por qué.
- Qué archivo modificar.
- Qué código utilizar.
- Qué comandos ejecutar.
- Qué resultado se espera.
- Qué hacer a continuación.

Si falta información, indícalo expresamente.

Si detectas que una petición contradice las fuentes, explica el motivo y propone una alternativa compatible.

Prioriza la coherencia arquitectónica, la seguridad, la mantenibilidad y la comprensión del código.


## 12. Normativa obligatoria de idioma

Consulta y respeta `docs/Normativa_de_idioma_y_comunicacion_CertiWatch_2026-12-21.md`.

El español es el idioma obligatorio para:

- Comunicaciones del proyecto.
- Documentación.
- Mensajes de commits.
- Títulos y descripciones de Pull Requests.
- Comentarios de revisión.
- Textos de interfaz y correos electrónicos.

Conserva en inglés únicamente los identificadores, nombres oficiales, tecnologías, comandos y convenciones técnicas que deban mantenerse por compatibilidad.

Los mensajes de commits utilizarán los prefijos establecidos en español, como `documentacion:`, `funcionalidad:`, `correccion:` y `pruebas:`.


## 13. Uso de Copilot Spaces y documentación compartida

Consulta y respeta el documento:

`docs/Normativa_de_uso_de_GitHub_Copilot_y_Copilot_Spaces_CertiWatch_2026-12-21.md`

Este documento establece cómo deben utilizar Bryan, Xiomara y Fred GitHub Copilot, Copilot Chat y Copilot Spaces.

Distingue entre:

- Copilot Spaces: contexto compartido y fuentes del proyecto.
- Repositorio GitHub: código y documentación versionada.
- `.github/copilot-instructions.md`: instrucciones compartidas para Copilot.
- Copilot Chat en el IDE: asistencia sobre el código y los archivos disponibles localmente.

No presupongas que Copilot Chat en el IDE tiene acceso automático a todas las fuentes del Copilot Space.

## 14. Procedimiento de asistencia

Antes de abordar una tarea:

1. Identifica el objetivo y el módulo afectado.
2. Consulta las instrucciones del repositorio.
3. Consulta las decisiones técnicas y la documentación pertinente.
4. Comprueba el código existente.
5. Explica la solución antes de realizar cambios importantes.
6. Respeta la distribución de responsabilidades.
7. Revisa y prueba los cambios realizados.

No consideres aprobada una decisión únicamente porque Copilot la proponga.


## 15. Coordinación y actualización documental

Cuando se aprueben cambios en la arquitectura, los modelos, las relaciones o los contratos entre aplicaciones:

- Contrasta los cambios con las fuentes vigentes.
- No modifiques unilateralmente decisiones compartidas.
- Actualiza la documentación cuando corresponda.
- Utiliza ramas y Pull Requests para integrar cambios.
- Señala cualquier contradicción entre documentos.

El español es obligatorio para las comunicaciones y los artefactos del proyecto, conforme a la normativa de idioma.