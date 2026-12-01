# Pruebas v0.3.2
- npm run check: correcto.
- npm test: 62/62 aprobadas; se actualizó la comprobación de la versión de caché.
- tests/toolbar_isolated.py: cinco grupos, controles conservados, negrita, alineación y anchuras 1440/1280/1024/390 sin desbordamiento de la barra; sin excepciones JS.
- tests/editor_isolated.py: catálogo, búsqueda, favoritos, fuente aplicada, paginación, filas de tabla, bloques, configuración de hoja y conservación del contenido, DOCX como ZIP/XML y cambio de mascota; correcto. Importación de fuente opcional no repetida en esta versión.
- Pruebas DOM aislado en Chromium con almacenamiento simulado; no certifican Safari, IndexedDB real ni iOS. Se requiere prueba en Mac del usuario.
