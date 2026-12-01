# Verificación v0.7
- npm run check: aprobado.
- npm test: 135/135 aprobadas (129 previas y seis nuevas).
- tests/personalization_isolated.py: aprobado con Chromium y almacenamiento simulado. Comprueba tema incluido, rechazo de bajo contraste, tema personalizado, favoritos, crear y aplicar colección sin modificar HTML, portadas de nota y carpeta, inserción de sticker y ancho móvil. Captura de pantalla del código real con recursos locales insertados para el entorno aislado.
- Regresión: study_isolated.py, creative_isolated.py e ink_isolated.py aprobadas.
- No se verificó Safari, IndexedDB real, selección de portada por archivo real, impresión ni el comportamiento de cada tema en todos los módulos. No se añadieron fuentes comerciales o nuevas mascotas. IA Kairumi y cobros reales pendientes.
