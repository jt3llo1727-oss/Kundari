# Pruebas de v0.21.2

- `npm run check`: sintaxis de todos los módulos y nuevos archivos.
- `npm test`: 205 pruebas, 197 anteriores (actualizadas dos expectativas de versión de caché) y 8 nuevas de contrato, límites, modo temporal, extracción literal, preferencias, alcance y adaptador simulado.
- `python tests/personal_isolated.py`: Chromium con almacenamiento simulado y respuestas simuladas; chat, preferencias automáticas, recuerdos revisados, recuperación en otro chat, contexto de múltiples turnos, temporal sin persistir, remonte, Kiremi y borrado. Se comprobó que HTML recibido se muestra como texto, no se ejecuta.
- `python tests/kairumi_isolated.py`: generación académica anterior y guardado revisado (Ollama simulado).
- `python tests/design211_isolated.py`: movimiento, accesorios, habitación, notitas, diseño y móvil.
- Pendiente: modelo Ollama real (no instalado aquí), Safari, almacenamiento real, servicio worker real, integración navegador-servidor (navegación local bloqueada por el entorno), latencia y auditoría de seguridad. Capturas con respuestas simuladas, no una prueba de calidad del modelo.
