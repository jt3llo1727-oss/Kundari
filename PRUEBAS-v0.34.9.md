# Kundari v0.34.9 · Kairumi Complete
Base acumulativa: ZIP v0.34.7. Mismo puerto predeterminado 4173 y mismo espacio de almacenamiento. Respaldar antes de actualizar.

## Cambios
- Centro de estudio: plan local basado en tarjetas pendientes, errores del último intento por pregunta y meta diaria. Acceso al mazo o examen de errores de la materia. No utiliza IA generativa ni predice dominio.
- Exportación JSON de métricas agregadas, sin títulos, identificadores, preguntas, respuestas ni conversaciones. El archivo sí contiene fecha y conteos; no equivale a anonimato garantizado.
- Cabeceras de protección de páginas estáticas (SAMEORIGIN y geolocalización desactivada). No constituye auditoría de seguridad completa.
- Identificador de caché y versión actualizados; se conservan recursos de Kiremi y servicios existentes. Cálculo de fecha diaria reutilizado en el plan.

## Comprobaciones
- npm test: 427/427; npm run check: correcto. Se actualizó la expectativa literal de versión de caché de una prueba anterior, manteniendo las demás aserciones.
- python tests/learning349_browser.py: correcto en Chromium aislado, datos sintéticos, descarga agregada, mazo filtrado y examen de errores. No prueba la navegación completa ni IndexedDB real.
- Pendiente: pruebas integrales Safari/iPad, Ollama/Whisper/Brave reales, comunicación automática con Kairumi Core, modelos 3D articulados, pruebas de rendimiento y auditoría de seguridad completa. No se incorpora nube en este paquete.
