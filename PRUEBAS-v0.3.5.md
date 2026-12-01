# Pruebas v0.3.5
- `npm run check`: correcto.
- `npm test`: 67/67 correctas. Se actualizó la expectativa de versión de caché en la prueba existente.
- `python tests/workspace_isolated.py`: correcto. Plegar y recuperar menú, ancho ganado, conservar contenido y selección para formato, hoja completa en 1280×900, 1024×768 y 390×844, zoom manual y navegación.
- `python tests/toolbar_isolated.py`: correcto, cuatro anchuras, modos de herramientas y enfoque.
- `python tests/editor_isolated.py`: correcto, fuentes, paginación, tablas, bloques, DOCX y mascotas.
- `python tests/creative_isolated.py`: correcto, 13 bloques, columnas, stickers, papel, zoom y plantillas.
- Pruebas Python: Chromium con DOM aislado, CSS y JS reales y almacenamiento simulado. No certifican Safari, iPad, persistencia real ni impresión.

## Historial
# Pruebas v0.3.4
- `npm run check`: correcto.
- `npm test`: 67/67 correctas (62 regresión, 5 nuevas).
- `python tests/creative_isolated.py`: correcto. Galería, inserción de bloques, tres columnas, estilo editable, sticker PNG, papel, zoom, paleta, plantilla y cambio de modo. Estado conservado al reabrir nota y crear desde plantilla dentro de la sesión.
- `python tests/editor_isolated.py`: correcto. Fuentes, paginación, edición de tablas, bloques, configuración, DOCX estructural y mascotas.
- `python tests/toolbar_isolated.py`: correcto. Posición de herramientas, enfoque, selección y cuatro anchos de pantalla.
Las pruebas Python usan Chromium con JS y CSS de producción, almacenamiento simulado en memoria y sin service worker. No certifican Safari, IndexedDB real, impresión PDF ni la experiencia de iOS. No se ejecutó prueba de importación de fuente opcional.
- Servidor Node: todos los recursos del manifiesto de caché respondieron por HTTP.

- Servidor Node: 43 recursos del manifiesto y app.js actualizada comprobados mediante HTTP local.
