# Pruebas Kundari v0.5.0
- `npm run check`: correcto.
- `npm test`: 121 pruebas aprobadas (111 anteriores + 8 de audio y 2 del endpoint local). El contrato de Whisper se prueba con un ejecutable de prueba, no con el motor real.
- `python tests/audio_isolated.py`: Chromium con almacenamiento simulado; importación WAV real, reproducción/tiempos, velocidad, bucle A-B, marcadores, importación SRT, edición, exportación SRT, búsqueda, reapertura y creación de nota vinculada.
- `python tests/ink_isolated.py`, `python tests/craft_isolated.py`, `python tests/exchange_isolated.py`: aprobadas en Chromium con almacenamiento simulado. No se certifican todos los flujos históricos.
- Pendientes: Safari, IndexedDB real, permisos de micrófono/MediaRecorder real, instalación y ejecución real de Whisper/FFmpeg, rendimiento en clases largas, audio en iOS, service worker y respaldo completo con audios grandes. No se incluyen modelos Whisper ni dependencias Python. Los planes de pago continúan como demostración y Kairumi no está integrado.
