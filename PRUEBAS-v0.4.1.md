# Verificación v0.4.1
- `npm run check`: correcto.
- `npm test`: 82/82 aprobadas (74 anteriores y 8 de planes).
- `python tests/billing_isolated.py`: aprobado en Chromium con almacenamiento simulado; catálogo, prueba gratuita, finalización, selección de método, persistencia simulada, enlace desde ajustes y anchura móvil.
- `python tests/library_isolated.py`: aprobado en Chromium con almacenamiento simulado; regresión de biblioteca, importación, anotaciones sobre imagen, apuntes vinculados y retorno al editor.
- No se han probado cobros reales: no están implementados. No se ha probado Safari ni almacenamiento IndexedDB completo en esta versión. El motor PDF especializado sigue pendiente de verificación.
- La captura de pantalla adjunta se obtuvo de la interfaz real en el entorno aislado de Chromium; no es un diseño conceptual ni una captura de Safari.
