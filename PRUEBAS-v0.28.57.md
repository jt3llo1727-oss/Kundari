# Kundari v0.28.57 — Premium Experience Studio
Base acumulativa: v0.28.51. No se han eliminado archivos de esa base.

## Implementado
- Mano alzada: suavizado opcional de muestras, deduplicación, presión normalizada, zoom 75–200%, rotación de lazo en incrementos de 15°, interfaz con desplazamiento interno y objetivos táctiles mayores.
- Lienzos integrados: filtro solo lápiz para tinta, suavizado, eventos agrupados cuando el navegador los ofrece, cancelación de gestos sin confirmar el trazo o el movimiento. Renderizado durante movimiento agrupado por frame.
- Mano alzada reutiliza un canvas de fondo de trazos confirmados durante el dibujo. Historial acotado por cantidad de muestras; documentos complejos pueden conservar menos pasos de deshacer. Sin benchmark cuantitativo.
- Seis plantillas oficiales incorporan bloques de progreso o colecciones; catálogo conserva 30 IDs y gratuidad. Las vistas previas muestran una representación estática de los nuevos bloques.
- Nuevos avisos y guía de versión, actualización de cache offline. Sin cambios intencionales de forma de carpetas, portadas, IA o mascotas.

## Verificación
- npm run check: correcto.
- npm test: 328 pruebas aprobadas.
- tests/premium57_browser.py: Chromium con archivos JS/CSS de producción e import map; almacenamiento simulado. Trazo, giro, lazo, deshacer/rehacer, entrada solo lápiz (rechazo del ratón), zoom, reapertura, cancelación de gesto en lienzo. Sin errores JS.
- Intentos de navegación HTTP local y HTTPS interceptada bloqueados por el entorno (ERR_BLOCKED_BY_ADMINISTRATOR). No se verificó IndexedDB real, service worker, Safari, Apple Pencil físico, gestos multitáctiles o rendimiento bajo carga. El modo solo lápiz no equivale a rechazo de palma garantizado. No se modificó la paginación ni se convirtió el lienzo integrado en superficie independiente. No se ha completado OCR, PDF.js real, ni todas las mejoras de las plantillas.

## Ejecutar
Respaldar los datos locales antes de sustituir el proyecto. Desde la carpeta descomprimida: `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`. Abrir http://127.0.0.1:4173/.
