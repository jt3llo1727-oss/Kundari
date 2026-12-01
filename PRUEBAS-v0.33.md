# Kundari v0.33 · Reliability & Performance
Base: Kundari-v0.32.10.zip. Versión semántica de package.json: 0.33.0. Mismo almacenamiento kundari-local-v1, puerto 4173 y diseño. No hay migración de esquema. Cierra las demás pestañas y exporta una copia independiente antes de actualizar.

## Implementado
- Exportación local: lectura del estado confirmado y binarios referenciados en una única transacción de solo lectura de IndexedDB. La exportación rechaza adjuntos faltantes; no duplica archivos. La copia manual de cuenta utiliza la misma lectura consistente.
- Los respaldos JSON locales nuevos contienen una huella SHA-256 de estado y blobs; se comprueba al verificar y restaurar. Detecta modificaciones accidentales, no autentica al autor, no cifra datos y no sustituye una copia externa. Requiere Web Crypto en contexto seguro (localhost o HTTPS). Respaldos antiguos sin huella siguen siendo admitidos con verificación estructural. La copia manual de cuenta no incorpora huella nueva.
- Ajustes → Mis datos → Probar escritura local: prueba transaccional con clave temporal, escritura, lectura y eliminación. No toca los apuntes ni certifica la cuota, durabilidad o almacenamiento de documentos grandes.
- El editor evita escrituras redundantes cuando el título y HTML no cambian; conserva el reintento cuando hubo error de guardado. No es una optimización integral de rendimiento.
- Borrado total confirmado: se reemplaza el estado en memoria y se limpian preferencias después de completar la transacción de almacenamiento, no antes. No añade papelera universal.
- Caché de la versión y novedades actualizadas.

## Verificación
- npm run check: aprobado.
- npm test: 386/386 (381 anteriores; seis pruebas de caché actualizan únicamente el prefijo de versión; cinco pruebas nuevas de huella, compatibilidad y archivos faltantes).
- python tests/reliability33_isolated.py: Chromium con almacenamiento simulado, prueba de éxito/error de escritura, lectura de respaldo con adjunto, escrituras redundantes y borrado fallido conservando datos en memoria.
- Servidor local de prueba en puerto 4189 con directorio de datos temporal: HTTP 200 para inicio, storage.js, reliability33.js y sw.js. Puerto por defecto sin cambios.
- python tests/reliability33_browser.py: intento de prueba con IndexedDB real bloqueado por ERR_BLOCKED_BY_ADMINISTRATOR al navegar al origen de prueba. No certifica almacenamiento real. Se incluye el guion para un entorno compatible con Chromium y Playwright.

## Pruebas manuales recomendadas en Mac
1. En la versión anterior exporta una copia independiente y verifica que contiene tus documentos. Cierra las pestañas anteriores, abre el proyecto nuevo con npm start (puerto 4173) y usa el mismo origen del navegador.
2. Ajustes → Mis datos → Probar escritura local. Debe indicar escritura, lectura y eliminación correctas. Si falla, no borres los datos del sitio; conserva el respaldo.
3. Crea un apunte de prueba e importa un TXT. Guarda y recarga. Confirma que ambos permanecen disponibles.
4. Exporta un respaldo nuevo, selecciona Verificar respaldo sin restaurar y elige ese JSON. Debe indicar SHA-256 comprobado. Verifica también una copia anterior; debe indicar formato anterior sin huella.
5. Solo con un perfil de prueba independiente, restaura un respaldo y comprueba archivos y apuntes. No ensayes borrados sobre datos de trabajo.

## Pendientes
Safari y dispositivos físicos, IndexedDB real, comportamiento simultáneo en varias pestañas (usar una sola instancia de edición), pruebas de documentos grandes, rendimiento comparativo, exportación avanzada fiel a PDF/DOCX, papelera universal, paginación rica y lienzo libre independiente. No se modifican las funciones de Kairumi, mascotas, pagos ni la infraestructura comercial. No se declara lista para producción ni Beta privada.
