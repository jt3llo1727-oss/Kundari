# Kundari v0.34.5 — Research & Audio
Actualización acumulativa de 0.34.3. Sin migración de almacenamiento ni cambios de puerto.

- Estudio de audio: búsqueda insensible a acentos, filtro por interlocutor, contador de segmentos, renombrado manual en conjunto, exportación TXT filtrada con o sin tiempos. El TXT completo, SRT y VTT anteriores se conservan.
- Chat: muestra extractos cuando el proveedor los devuelve, enlaces HTTP(S) validados y exportación de respuesta con referencias. No implica verificación factual independiente. Los extractos se conservan en historial local.
- Audio Learning: edición del segmento actual de un podcast, con validación y conservación del apunte original. Los guiones de lectura literal no se alteran desde el editor de segmentos.

## Verificación
`npm run check` correcto; `npm test`: 419/419 (tres pruebas nuevas). No se ejecutaron pruebas de interfaz, motores reales, Safari, iPad ni almacenamiento real para esta entrega. Se conservan las integraciones existentes; la diarización automática no está implementada. Whisper requiere instalación y configuración local; búsqueda Brave requiere clave propia; audio WAV depende de FFmpeg y voces compatibles. No se comprobó la calidad de resultados de IA ni voces. No integra automáticamente Kairumi Core independiente.

## Actualización
Respalda apuntes, conversaciones y datos del servidor. Detén servidor anterior. Conserva el perfil y origen http://127.0.0.1:4173/; abre la carpeta nueva y ejecuta `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start` con modelos instalados. Consulta la configuración previa de Whisper y Brave en README. Cierra pestañas anteriores para permitir actualizar la caché.
