# Kundari v0.40.0 · Estudia conmigo
Base acumulativa: v0.39.0. Puerto y almacenamiento anteriores conservados.

- Práctica guiada desde Kiremi → Estudia conmigo, el editor y Apuntes vivos.
- Tres modos: explicar con palabras propias, simulación de examen oral y repaso activo. Preguntas locales basadas en el comienzo de fragmentos literales del apunte; no son preguntas clínicas validadas.
- Respuesta escrita, lectura opcional de pregunta con voz del dispositivo, grabación temporal de hasta dos minutos y reproducción. Transcripción opcional usando el servidor Whisper local si está configurado (KUNDARI_WHISPER_BIN y KUNDARI_WHISPER_MODEL).
- Comparación con el fragmento original, revisión orientativa de Kairumi vía motor configurado, autoevaluación voluntaria. Historial de hasta 80 intentos por apunte; se distingue material editado. No altera el contenido del apunte ni sus resultados de Apuntes vivos.
- Abrir el chat único con el apunte como contexto y borrador de práctica; no envía mensajes sin confirmación del usuario.

## Verificación
- `npm run check`: aprobado.
- `npm test`: 521 pruebas aprobadas.
- `tests/tutor400_ui.py`: Chromium aislado, almacenamiento simulado y respuesta IA simulada; práctica escrita, comparación, evaluación, historial al reabrir y presentación móvil. No prueba micrófono físico, lectura de voz, Ollama, Whisper reales, Safari ni persistencia IndexedDB real.
- Sin eliminar archivos del ZIP anterior. Las preguntas locales se basan en fragmentos (hasta 30), no en evaluación semántica; las valoraciones son autoevaluaciones, no calificaciones automáticas.

## Ejecución
`npm i`
`KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`
http://127.0.0.1:4173/
