# Reading Studio · v0.28.46
Base acumulativa: v0.28.45. Se mantienen las modalidades de hoja, portadas, carpetas, editor y Kairumi.

- Texto y citas: permite seleccionar texto de TXT, EPUB o PDF con texto incorporado (requiere PDF.js), guardar una cita local o insertarla en un apunte vinculado con título y página. El usuario puede editar el fragmento. No altera el original.
- Anotaciones: filtro por texto y página actual; las citas se distinguen de comentarios.
- Tinta: grosor y opacidad independientes para lápiz y resaltador durante la sesión; valores por trazo persistentes y utilizados en exportación y borrador. Los trazos antiguos mantienen valores predeterminados.
- Indicador de posición en PDF avanzado y EPUB (no mide tiempo ni lectura efectiva).

## Verificación
`npm run check` y `npm test`: 318 pruebas aprobadas. `python tests/reader46_browser.py`: navegador Chromium, almacenamiento simulado; importación TXT, selección, filtro de citas, inserción vinculada, importación de imagen, grosor y opacidad y reapertura comprobados.

## Limitaciones
PDF.js sigue siendo opcional: ejecutar `npm run lector:instalar` una vez desde la raíz, con conexión, y recargar. La instalación no pudo completarse en el entorno de verificación; no se probó el motor PDF real, EPUB nuevo, ni exportación de trazos personalizados en PDF. El visor nativo se mantiene sin extracción ni dibujo. No incluye OCR, resaltado de texto directamente sobre PDF, miniaturas ni anotaciones PDF interoperables. La exportación PDF anotada preexistente rasteriza. Safari, IndexedDB real y sincronización entre dispositivos pendientes.
