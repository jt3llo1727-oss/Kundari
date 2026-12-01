# Verificación v0.15
- `npm run check`: sintaxis aprobada.
- `npm test`: 183 pruebas aprobadas, incluidas 6 nuevas (compatibilidad de hojas antiguas, límites, ajuste geométrico, borrador, rutas EPUB y estructura PDF).
- `python tests/ink_isolated.py`: herramientas originales, borrado parcial/completo, lazo, movimiento, historial, reapertura, PNG e inserción, adaptación móvil.
- `python tests/notebook_isolated.py`: primera hoja original, creación, duplicado, cambio de orden, eliminación, geometría y reapertura en hoja activa.
- `python tests/library2_isolated.py`: flujo anterior de lector, búsqueda EPUB, orden del spine, zoom, PDF desde imagen y borrador. PDF generado leído con pdfinfo (1 página, PDF 1.4).
- Las pruebas de interfaz se ejecutaron en Chromium con módulos de producción y almacenamiento simulado; el import dinámico de EPUB se resolvió mediante los módulos del arnés. No verifican Safari, IndexedDB, service worker, voz real, Apple Pencil ni PDF.js instalado. El PDF anotado desde PDF original queda por comprobar.
- No se promete lanzamiento comercial ni equivalencia completa a Goodnotes.
