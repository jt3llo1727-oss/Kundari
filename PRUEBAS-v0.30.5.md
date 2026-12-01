# Kundari v0.30.5 — Refinement
Base acumulativa: Kundari v0.29.5. No se altera la jerarquía, identidad, carpetas, portadas ni mascotas.

## Cambios
- Ajustes → Mis datos → Recuperar apuntes: hasta tres instantáneas locales de notas, manuales o automáticas al guardar (intervalo mínimo de cinco minutos), límite de 6 MiB por instantánea. Se guarda en la misma base IndexedDB existente sin migración de esquema. Un fallo de copia automática no impide el guardado ordinario. Recuperar crea una nota independiente y no sobrescribe la original. Las copias no incluyen blobs, datos de IA ni otros registros; las referencias pueden apuntar a recursos que ya no existan. La restauración completa o borrado de datos limpia estas instantáneas. Exportar respaldos completos sigue siendo esencial.
- Navegación por número de hoja; modo vertical usa posiciones reales de las hojas, horizontal conserva columnas. Tamaño personalizado y margen en mm en Configurar hoja. Composición libre seleccionable desde Vista, añade un lienzo si no hay uno y mantiene el texto. No es un editor infinito ni una superficie independiente.
- Previsualizaciones oficiales reutilizan HTML durante la sesión de Comunidad; ajustes de legibilidad y controles en pantallas estrechas. Se mantienen las 30 plantillas. No se rediseñaron todas individualmente.
- No se modifica la fecha de edición del apunte al confirmar el mismo texto/título; se conserva la llamada a guardar para otros metadatos.

## Verificación
`npm run check`: correcto. `npm test`: 341/341. Seis pruebas antiguas de caché actualizadas a 0.30.5 manteniendo la comprobación de sus recursos.
`python tests/refinement305_isolated.py`: correcto, Chromium con almacenamiento simulado. Comprueba navegación de dos hojas, copia y recuperación sin sobrescribir, persistencia simulada y composición libre con texto intacto.
`python tests/refinement305_browser.py`: bloqueado por ERR_BLOCKED_BY_ADMINISTRATOR al intentar navegación HTTPS interceptada. No se certifica IndexedDB real ni Safari. Sin prueba física en iPad, iPhone, Mac o Windows. No se mide rendimiento global. Pendientes paginación vertical automática, lienzo independiente, mejoras profundas de plantillas, protección de blobs, sincronización y conexión independiente de KAIRUMI Core.

Arranque habitual: `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`. Exporta respaldo antes de actualizar. URL local: http://127.0.0.1:4173/.
