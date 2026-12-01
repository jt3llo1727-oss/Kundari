# Kundari v0.41.0 · Una clase, todo listo
Base acumulativa: v0.40.0. Puerto local sin cambios: 4173.

- Desde Mis audios, Preparar clase, menú contextual y reproductor/transcripción.
- Nueve formatos locales: apuntes, resumen extractivo, guía de preguntas, tarjetas y ejercicios de completar, esquema textual, tabla de referencias, plan sugerido y guion de lectura literal.
- Partes de hasta 12 fragmentos, con referencias de tiempo cuando existen; las anotaciones libres no tienen tiempos inventados. Ir al audio abre la fuente en el instante correspondiente si el formato permite buscar.
- Síntesis opcional mediante Kairumi: editable, no se verifica automáticamente y requiere revisión. Los demás formatos son extractivos o plantillas locales, no generación semántica avanzada.
- Un apunte editable por guardado, vinculado al audio original, con tarjetas/ejercicios disponibles en Apuntes vivos; sin duplicar el archivo de audio. El guion se puede usar con las herramientas de escucha existentes, no genera por sí mismo un podcast nuevo.
- 526 pruebas Node aprobadas; comprobación de sintaxis aprobada. Chromium aislado con almacenamiento y respuesta de IA simulados: preparación, seis formatos, revisión, guardado, vínculo, ejercicios, síntesis editable y vista móvil. No se probó la reproducción de referencias con un audio físico en esta prueba, Whisper, Ollama real o Safari.

Ejecutar `npm i` y `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`.
