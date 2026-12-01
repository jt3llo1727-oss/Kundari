# Pruebas v0.13
- npm run check: aprobado.
- npm test: 172/172 (incluye cinco pruebas nuevas: ecuaciones, referencias, unión de hojas y marca de agua).
- Chromium aislado: pro_editor_isolated.py aprobado; índice sin duplicados, estructura de fracción, notas finales, bibliografía, dos columnas, marca de agua y encabezado, abrir/cerrar sin cambios, nueva hoja, guardado, reapertura, encabezados de tabla y ancho. 
- Regresión word_isolated.py y exchange_isolated.py aprobadas: formato, búsqueda, historial, pestañas, importación DOCX/PPTX/Markdown, exportación DOCX y vista de impresión.
- Las pruebas de navegador usan almacenamiento simulado y no validan Safari, IndexedDB, service worker real, inferencia local ni impresión física. El resto del código se conserva de v0.12; no se reejecutó cada prueba manual.
