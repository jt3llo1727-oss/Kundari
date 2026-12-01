# Kundari 0.54.9 · Kairumi · Paquete 06: Voz y conversación oral

Base acumulativa 0.54.8. Puerto 4173, editor y sistemas anteriores intactos. Cobros reales desactivados.

- Chat único: dictado directo en español, parada del dictado y revisión manual antes de enviar. Activación voluntaria de lectura de las respuestas con voces locales en español; sin necesidad de adoptar una mascota. El dictado solicita consentimiento y puede usar el proveedor del navegador.
- Estudia conmigo: simulacro oral existente con estilos Amable, Chismecito y Grosero (exigente sin humillación personal), lectura de preguntas y retroalimentación, velocidad pausada/normal/rápida, dictado revisable y botón de detener lectura. Se conserva la grabación temporal y la transcripción Whisper local opcional.
- Revisión directa con Kairumi de la respuesta frente al fragmento original, con opción de comparar sin modelo. El estudiante decide cómo clasificar su intento; no se atribuye una calificación objetiva automática. Se conserva el historial y la navegación a la fuente.
- No se envía el dictado al modelo hasta pulsar Enviar o Revisar. El micrófono se activa únicamente por solicitud y consentimiento. La lectura requiere una voz local en español disponible en el sistema.

## Verificación
621 pruebas automáticas (5 nuevas), revisión sintáctica y dos recorridos aislados de Chromium: examen oral y chat único. Reconocimiento, síntesis, modelo y persistencia simulados. No se probó el micrófono físico, la reproducción real, Ollama real ni Whisper real. No es conversación dúplex en tiempo real; son turnos de voz revisables. La generación de podcasts del sistema previo se conserva, no se amplió en este paquete.
