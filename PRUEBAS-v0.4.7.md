# Pruebas v0.4.7
- npm run check: sintaxis correcta.
- npm test: 111/111 (106 previas + 5 nuevas). Comprobaciones de ZIP y CRC, Markdown y configuración de impresión.
- tests/exchange_isolated.py: Chromium, almacenamiento simulado. Importación DOCX comprimido con título, negrita y tabla; PPTX comprimido con texto; Markdown; exportación Word con encabezado/pie/PAGE y XML válido; Markdown descargado; vista vertical, salto explícito y numeración.
- tests/ink_isolated.py y tests/craft_isolated.py: regresiones aprobadas.
- No se probó impresión física ni PDF generado por el diálogo de Safari, importación de imágenes Office en navegador real, compatibilidad de Word con todos los estilos, IndexedDB real ni todos los flujos de versiones históricas. Las pruebas aisladas no sustituyen la prueba en el equipo de la usuaria.
