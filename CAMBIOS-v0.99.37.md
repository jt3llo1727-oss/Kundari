# Kundari 0.99.37 — Paquete 2, primera revisión acumulativa

Base: Kundari-paquete-01-v09934.zip. Se conservan los recursos gráficos, el sistema de personalización, el Dock y los datos y funciones de la base. Esta es una primera entrega funcional de los bloques 0.99.35–0.99.37, no el cumplimiento integral de todas las especificaciones.

## Cambios implementados

- **0.99.35:** directorio de herramientas accesible desde el menú existente, con las siete categorías, búsqueda sin distinción de acentos, favoritos persistentes en el perfil, reordenamiento por flechas, herramientas recientes y acceso directo a las pestañas del centro de estudio. Muestra el examen existente en curso cuando corresponde. Las rutas abren los módulos originales; no son maquetas.
- **Estudio:** filtros por tipo en el banco de preguntas y el generador de exámenes, opción de mantener el orden de preguntas y opciones, navegación directa por número, marcado de preguntas y contador de respuestas reales; las preguntas sin texto no cuentan como respondidas. Se conservan la calificación y la repetición espaciada de la base. Los campos de vinculación a fuentes se agrupan en un apartado desplegable.
- **0.99.36:** sección de pendientes dentro de Productividad, con filtros de estado, fecha (hoy, próximas, atrasadas), materia, prioridad y búsqueda; orden por fecha o prioridad. Cinco niveles de prioridad (incluido sin prioridad) también en Agenda. Crear y editar desde la lista con campos esenciales y detalles desplegables, notas, vínculo con apunte y recordatorios existentes. Las actividades recurrentes permiten agrupar por nombre de rutina y ver una vista previa de duración, horario y días antes de guardar. Los nombres de grupo son opcionales y las actividades antiguas no se migran. Conserva los flujos anteriores de calendario, proyectos y concentración.
- **0.99.37:** interfaz de Kundari Voice con acceso a las transcripciones existentes y filtro real por texto o segmentos, sin llamadas nuevas a proveedores. Ajustes móviles de las pestañas de audio y productividad para que se distribuyan en varias filas cuando sea necesario. Acceso directo a la mesa de investigación y biblioteca documental desde el directorio; se mantienen lectores, grabaciones y podcasts existentes. No se introduce un lector nuevo ni servicios de audio nuevos.
- Actualización de package.json, indicadores de versión, rutas de activos y caché a 0.99.37-r1. No requiere variables de entorno ni migraciones nuevas para esta revisión.

## Verificación ejecutada

- `npm run check`: correcto.
- `npm test`: 855 aprobadas, 0 fallidas, 0 omitidas (851 de la base y 4 nuevas). Se actualizaron referencias de versión, incluidas las expresiones regulares de la caché, sin retirar pruebas.
- `tests/tools9937_browser.py`: correcto en Chromium con servicios y almacenamiento simulados. Comprueba favoritos, búsqueda y navegación al simulador, creación de examen por tipo y orden, marcado y salto de preguntas, creación/edición/filtro de pendientes, vista previa y persistencia del grupo y días de una actividad recurrente, acceso a Voice y filtro de transcripciones. Se generan capturas en tamaños 1440×900 y 390×844.
- `tests/studio9934_browser.py`: regresión correcta: búsqueda y aplicación de formato, historial de personalización y renderizado original de carpetas y cuadernos. No se han probado dispositivos Apple reales ni Safari, ni la sincronización con producción.
- Para repetir las pruebas de navegador, instalar Playwright para Python y Chromium y ejecutar `CHROMIUM_PATH=/ruta/a/chromium python tests/tools9937_browser.py`. Las capturas se guardan en test-results o KUNDARI_SCREENSHOTS.

## Pendientes y límites

- Los requisitos no implementados del paquete 1 siguen pendientes (ver CAMBIOS-v0.99.34.md).
- Centro de herramientas: falta completar un espacio principal a pantalla completa y el inventario exhaustivo de herramientas contextuales, arrastre directo, vistas previas de todos los recursos recientes y personalización ampliada de accesos.
- Estudio: falta rediseño exhaustivo de flashcards, mapas, guías, casos clínicos, resultados por tema, flujos de dificultad/retroalimentación y edición múltiple, con pruebas visuales en todos los tamaños. Se conserva la funcionalidad anterior.
- Productividad: agrupación por nombre de actividad, no un constructor de rutinas independiente; faltan arrastre, subtareas y descansos, recurrencia de pendientes, tablero/calendario específicos de pendientes y reorganización inteligente. Los recordatorios continúan dependiendo de que Kundari esté abierto; no se implementaron push en segundo plano.
- Voice, lectura e investigación: falta la renovación completa de pantallas de grabación, podcast, transcripción, lectores y bibliografía. No se validaron micrófono, transcripción en la nube, generación de podcasts, archivos externos ni servicios de IA reales.
- No se modificaron los sistemas de permisos comerciales, pagos, proveedores de IA ni colaboración; corresponden a los siguientes paquetes. No se comercializan funciones nuevas ni se declara preparación completa para App Store.
- La base contiene otras funciones históricas que no fueron auditadas individualmente en esta revisión. No se han comprobado cuentas reales, Render, Supabase ni iPad físico. No desplegar sin respaldo y pruebas en rama separada.

## Instalación de prueba

Descomprimir en la raíz de una rama de prueba del repositorio, conservar los datos y configuración privada, ejecutar `npm run check`, `npm test` y verificar la versión con `node -p "require('./package.json').version"`. El ZIP es completo y acumulativo, no hace falta instalar el paquete 1 antes. No reemplazar datos de producción ni subir el archivo ZIP al repositorio. No se cambia el servicio Render ni se requieren migraciones nuevas.
