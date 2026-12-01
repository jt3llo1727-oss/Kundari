# Validación v0.21.3
- `npm run check` aprobado; `npm test`: 211/211, incluye 6 nuevas pruebas y actualización de 2 aserciones de versión de caché. Exportación WAV real Linux con eSpeak + FFmpeg y dos voces; comprobación RIFF/PCM.
- `python tests/audio_learning_isolated.py`: aprobado, lectura fiel, navegación, pausa/reanudación, persistencia de posición, podcast solo/dúo, voces, guardado y vínculo a nota. Usa Chromium aislado, almacenamiento, SpeechSynthesis, Ollama y respuesta WAV simulados.
- `python tests/personal_isolated.py` y `python tests/experience_isolated.py`: aprobados, regresión de Kairumi y experiencia v0.16.
- No se verificó voz real en navegador ni macOS, Safari, Ollama real, IndexedDB o reproducción en segundo plano. No se afirma que todos los módulos estén comercialmente terminados.
