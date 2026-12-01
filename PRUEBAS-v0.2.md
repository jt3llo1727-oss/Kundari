# Pruebas de v0.2.0

Entorno de construcción: Node.js v22.16.0, Python 3.13, Chromium disponible.

## Ejecutadas
- `npm test`: 9/9 pruebas unitarias correctas (estado inicial, identidad de notas, filtro, repaso correcto e incorrecto, tarjetas pendientes, validación de respaldo, extracción literal, fecha local).
- `npm run check`: análisis sintáctico correcto de JavaScript de aplicación y servidor.
- Servidor local: respuesta HTTP 200 y comparación byte a byte de los 24 recursos estáticos en puerto 4182.

## Bloqueadas / pendientes
- La automatización con Playwright y Chromium no pudo navegar al servidor local: `net::ERR_BLOCKED_BY_ADMINISTRATOR`. La prueba de flujo no llegó a ejecutar ninguna interacción. No se afirma que la interfaz, IndexedDB, instalación PWA, grabación, exportación por impresión ni restauración estén verificados en navegador real.
- No se realizaron pruebas en dispositivos iOS, iPadOS o Android; no se publicaron aplicaciones.
- Falta revisión de seguridad, accesibilidad, rendimiento, migraciones y pruebas con archivos reales grandes.

## Repetir prueba de navegador opcional
1. Ejecutar `npm start`.
2. En otro terminal, instalar Playwright en un entorno Python propio si se desea: `python -m pip install playwright` y disponer de Chromium. Por defecto el script busca `/usr/bin/chromium`; define `CHROMIUM_PATH` si está en otra ruta.
3. Ejecutar `python tests/browser_smoke.py`. Usa un contexto aislado que no altera tu perfil cotidiano. Configura `KUNDARI_URL` si se cambió el puerto. La prueba intenta bienvenida, mascota, edición, carpeta, búsqueda, exportación HTML, tarjetas, agenda, biblioteca, respaldo, restauración y persistencia. Es una prueba incluida para completar, no un resultado aprobado.

Las pruebas unitarias cubren el modelo heredado, no validan visualmente las nuevas pantallas ni el cuestionario. Se incluye la prueba de interacción actualizada para repetirla.
