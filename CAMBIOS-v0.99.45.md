# Kundari 0.99.45 · Paquete 5 (primera revisión)
Base: paquete 4, 0.99.41. El puerto local sigue siendo 4173. No se ha publicado en GitHub ni Render.

## Cambios implementados
- 0.99.42: primera capa del Kundari Design System: tokens semánticos reutilizables de espaciado, radio, tipografía, superficies, foco y movimiento, derivados de los colores existentes. Aplicación acotada a encabezados, buscadores, directorio, ajustes y controles de personalización; no modifica el papel, los bloques del documento, el arte ambiental ni portadas.
- 0.99.43: buscador en la galería de widgets reales, sin modificar las preferencias hasta Guardar; búsqueda de secciones en Ajustes, incluidas coincidencias de encabezados internos. Se conserva el sistema original de widgets, fondos, Dock, barra inferior y accesos.
- 0.99.44: controles compartidos de historial y categorías del estudio de carpetas/cuadernos, navegación horizontal por teclado y medidas táctiles, sin sustituir el renderizador ni las texturas. La biblioteca conserva su funcionamiento y organización previos; no se introduce migración de apariencia.
- 0.99.45: buscador universal local con resultados agrupados, categorías, acceso directo a flashcards, actividades de rutinas y herramientas existentes; búsquedas en transcripciones. Mantiene acceso a notas, carpetas, cuadernos, documentos y agenda. Selector compacto de categoría móvil y navegación por teclado. Mejora el contexto de grupos del buscador de comandos del editor; flechas/Home/End para enfocar sus pestañas existentes. Las búsquedas no llaman proveedores externos. No se introduce un historial persistente de términos privados.
- Identificadores de versión, package-lock, metadatos del servidor y caché actualizados. El módulo design9945.js se incluye en precaché. Los cuatro fallos iniciales de pruebas correspondían a expresiones regulares de la versión anterior, incluida la que verificaba rutas de archivos; se corrigieron sin eliminar pruebas ni relajar los controles.

## Matriz de auditoría de esta revisión
| Área | Estado |
|---|---|
| Tokens y componentes | Primera capa aplicada a controles seleccionados, no todos los módulos |
| Inicio, navegación y widgets | Filtro de catálogo y refinamiento; no rediseño integral ni widgets nuevos |
| Biblioteca y personalización | Renderizador conservado, controles y teclado; sin selección múltiple nueva |
| Editor | Buscador, foco y pestañas existentes; sin reestructuración total de comandos ni nuevo motor |
| Buscador universal | Cobertura ampliada local; faltan conversaciones, exámenes, guías, plantillas, búsquedas recientes y resaltado |
| Comunidad, compartir, Kiremi, Voice, mascota | Funciones previas conservadas; renovación pendiente |
| Ajustes | Búsqueda de secciones; no nueva estructura completa |
| Accesibilidad | Foco, teclado y reducción de movimiento en controles modificados; auditoría completa pendiente |
| Sincronización, IA, pagos y colaboración | Código anterior; pilotos siguen desactivados por defecto, sin nuevas activaciones |

## Verificación
`npm run check`, `npm test`, `tests/studio9934_browser.py`, `tests/design9945_browser.py`. Las pruebas de navegador usan Chromium, almacenamiento y endpoints simulados. No representan pruebas en Safari físico ni Supabase/Render reales. Las capturas muestran el código en ejecución con datos de prueba. No se han probado todas las resoluciones ni realizado comparativas exhaustivas antes/después. Los cambios son una primera revisión parcial del paquete, no el cumplimiento integral de los 29 apartados. Pendientes de los paquetes anteriores continúan vigentes. No publicar como 1.0 ni activar compras o servicios experimentales sin pruebas externas.
