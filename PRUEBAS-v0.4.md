# Pruebas v0.4.0
- `npm run check`: sintaxis correcta de app y módulos nuevos.
- `npm test`: 74/74 (67 anteriores y 7 nuevas; expectativa de versión de caché actualizada).
- `python tests/library_isolated.py`: pasa importación local con almacenamiento simulado, carpetas anidadas, búsqueda, favoritos, cambio de vista, edición de portada (color/título/autor), lector de imagen y texto, trazos, marcadores, comentarios, apunte simultáneo, vínculo y vuelta al editor, búsqueda en texto y adaptación móvil. Comprobación del estado persistido simulado.
- `python tests/creative_isolated.py`: pasa regresión de 13 bloques, columnas, estilo, sticker PNG, papel, zoom, paletas y plantillas.
- `python tests/workspace_isolated.py`: pasa regresión de menú plegable, selección, hoja completa responsive, zoom manual y navegación.
- Servidor Node: recursos del manifiesto HTTP comprobados.
- Las pruebas aisladas usan código JS/CSS de producción con almacenamiento simulado, sin service worker y sin navegación HTTP real. El navegador de este entorno bloquea 127.0.0.1 con ERR_BLOCKED_BY_ADMINISTRATOR. Pendiente verificar IndexedDB real, respaldo/restauración con nuevos archivos en Safari y visor PDF nativo. La descarga de PDF.js falló por bloqueo DNS (EAI_AGAIN); el instalador opcional y ruta de renderizado PDF.js se incluyen pero no fueron ejecutados con el motor real. No se garantiza compatibilidad de dispositivos Apple.

Historial en PRUEBAS-v0.3.5.md y demás registros.
