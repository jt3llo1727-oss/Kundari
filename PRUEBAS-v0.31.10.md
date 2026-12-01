# Kundari v0.31.10 · Premium Design Studio
Base acumulativa: v0.31.7. Se conservan los archivos y funciones anteriores; IA, mascotas, nube y pagos sin cambios.

- Organizar bloques: selección múltiple dentro de una hoja, movimiento conjunto por flechas o arrastre en el panel, copia y pegado de propiedades tipográficas entre bloques de texto. En modo vertical se selecciona la hoja. No modifica las tablas y lienzos internos.
- Paginación vertical: Organizar herramientas → Distribuir hojas. Distribuye por altura bloques completos, manteniendo los saltos previos y guardando una versión anterior. Los bloques más altos que una página no se dividen, y las hojas con texto suelto sin bloque se mantienen. No es paginación automática mientras se escribe.
- Plantillas: 16 ejemplos adicionales reciben refinamiento individual de contenido y estructura; se mantienen los 14 refinados en 0.31.7, las 30 gratuitas, identificadores, modalidades y bloques editables. No implica rediseño gráfico integral ni atlas anatómico profesional. El visor conserva el modo completo y zoom.
- Estilos del panel de bloques y legibilidad editorial. No se modifica el diseño aprobado de carpetas y cuadernos.

## Verificación
- npm run check: aprobado.
- npm test: 353/353; 3 pruebas nuevas; los tests anteriores del caché solo cambian la versión esperada.
- tests/design3110_previews.py: 30 visores, ajuste completo, zoom, cierre, foco y vista móvil en Chromium aislado.
- tests/design3110_browser.py: selección múltiple, copia de formato, desplazamiento por flechas, distribución de 40 párrafos y reapertura sin pérdida de orden; almacenamiento simulado. Arrastre múltiple implementado pero no probado por gesto real.

Pendiente: arrastre directamente sobre la hoja, paginación automática con división de párrafos, lienzo independiente, ilustraciones detalladas, filtros y máscaras avanzados adicionales, revisión visual individual exhaustiva, fondos para cuadernos, Safari, Apple Pencil e IndexedDB real, exportación fiel. No constituye una versión lista para producción.
