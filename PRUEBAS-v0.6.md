# Verificación v0.6
- npm run check: correcto.
- npm test: 129/129 aprobadas (121 anteriores y 8 nuevas).
- tests/study_isolated.py: aprobado en Chromium con almacenamiento simulado: tarjeta vinculada, programación de repaso, banco de preguntas, examen mixto, reanudación, autocorrección objetiva, autoevaluación, práctica de errores, estadísticas y ancho móvil.
- tests/audio_isolated.py, tests/craft_isolated.py, tests/ink_isolated.py: aprobadas como regresión.
- No se verificó Safari, IndexedDB real, recuperación tras cierre, micrófono, Whisper ni el flujo completo de pagos (siguen simulados). La captura del centro es de Chromium con datos de prueba. La calificación de preguntas abiertas es manual; las estadísticas reflejan registros nuevos. No se implementó Kairumi.
