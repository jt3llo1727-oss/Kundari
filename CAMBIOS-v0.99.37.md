# Kundari 0.99.37 R2 — Editor editorial

Actualización incremental desde 0.99.36 R2 o desde 0.99.37 original. No modifica la base de datos, el motor de sincronización, los apuntes, recursos privados, personalizaciones ni las texturas originales.

- Barra de pestañas de ancho completo, cinta de formato compacta con deshacer/rehacer, panel de categoría lateral en escritorio y zona inferior en pantallas estrechas. En móvil las seis pestañas se muestran juntas (dos filas en pantallas muy estrechas) y el formato se distribuye en filas; el panel de herramientas conserva su buscador.
- Los controles heredan los colores existentes, sin imponer rosa ni cambiar el tema. Estado activo con colores de navegación elegidos y contraste asociado. Navegación compacta/completa seleccionable desde Vista; reutiliza preferencias existentes.
- Paneles con iconos, etiquetas breves y nombres completos accesibles; búsqueda y conteo real, grupos de herramientas, acciones originales, acceso directo a favoritos y personalización de los favoritos existentes.
- Estudio creativo con ventana más amplia, galerías reales, previsualización editable, importación tipográfica y diseños guardados existentes.
- Lienzo libre: miniaturas SVG de las páginas reales del proyecto; se conserva el motor actual de objetos, capas, exportación, presentación y guardado.
- Tabla: estructura y estilo separados, vista previa de los colores, selección de celda validada y confirmación antes de borrar fila o columna.
- Lector: barras y controles más compactos y adaptables. Se conserva el motor y las operaciones anteriores, sin nuevas promesas de edición de PDF.
- La compilación 0.99.37-r2 tiene una caché independiente de la 0.99.37 anterior y se versiona y el nuevo módulo se incluye en su lista de recursos.

## Verificación
- npm run check y npm test.
- tests/editor9937_browser.py: prueba con módulos reales de la app, datos desechables locales y almacenamiento simulado, Chromium a 1440, 834 y 390 px. Comprueba formato, búsqueda, favoritos, paneles, inserción de diseño, colores de tabla, dibujo y miniaturas de lienzo.
- Los controles de PDF se verificaron con la prueba reader571_browser.py y motor PDF simulado; no se verificó la decodificación de PDF real ni iOS nativo.
- El instalador valida anclas antes de escribir; no incluye datos privados ni requiere eliminar caché o almacenamiento.
