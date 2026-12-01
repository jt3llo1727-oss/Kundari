# Validación v0.19
- `npm run check`: correcto.
- `npm test`: 191/191. Incluye seis pruebas nuevas de estado, citas, coordenadas, repetición, mapas y WAV.
- `python tests/learning_isolated.py`: correcto: carga de imagen, máscara por arrastre, repaso, mapa, SVG, bibliografía TXT y creación de apunte.
- `python tests/audio_isolated.py`: correcto: WAV real, recorte A–B de 3 segundos, nombre de interlocutor en SRT, transcripción, marcadores, reapertura y nota.
- `python tests/study_isolated.py`: correcto.
- `python tests/experience_isolated.py`: correcto.
Pruebas aisladas de Chromium con almacenamiento simulado; no equivalen a verificar Safari, IndexedDB real, Whisper, Ollama o dispositivos táctiles. Los archivos antiguos permanecen; se actualizaron pruebas de caché y dependencias de los arneses de interfaz. No se hizo validación integral de todos los módulos.
