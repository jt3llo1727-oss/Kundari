# Kundari 0.52.0 — Auditoría de estabilidad, primera pasada

Base: Kundari-v0.51.0.zip. Se conserva el puerto 4173, host 127.0.0.1 por defecto, esquema de datos v1 y nombre de IndexedDB `kundari-local-v1`. No se añaden dependencias. No se modifican el diseño de colecciones, el sistema de planes ni los importes de recompensas.

## Correcciones
- Arranque: el estado local nulo, falso o de otro tipo primitivo se rechaza en lugar de tratarse como una biblioteca sin datos. Una apertura de IndexedDB bloqueada muestra un error; una conexión antigua se cierra al cambiar la versión de la base.
- Al eliminar archivos, audios o ejemplos, los registros de estado y los binarios se guardan/eliminan en una misma transacción de IndexedDB. Las eliminaciones pendientes se conservan en memoria para el reintento tras fallo de guardado; no se aplican si una instantánea aún contiene el archivo. La restauración y el borrado total limpian esa cola.
- Los formularios genéricos bloquean envíos repetidos mientras el manejador está en ejecución y no cierran una ventana nueva abierta por el manejador.
- Servidor estático: GET/HEAD con longitud y MIME adecuados; entrega por streaming y rangos simples de bytes (206/416); verificación de rutas reales para impedir lectura mediante enlaces simbólicos fuera de `public`. Service worker con rango simple sobre recursos en caché y versión de caché renovada.

## Verificación realizada
- `npm run check`: correcto.
- `npm test`: 548/548, incluidas cinco pruebas adicionales (rangos HTTP, servidor estático real, rango en caché simulado, contrato de almacenamiento y módulos cacheados).
- Servidor completo con directorio de datos temporal: GET/HEAD de Inicio y respuesta 206 para 44 bytes de WAV de la clase de ejemplo.
- `python tests/audit520_ui.py`: Chromium con módulos reales cargados mediante Blob y almacenamiento/fetch simulados. 19 destinos en dos resoluciones (1440×900 y 390×844), bienvenida y ejemplo opcional, creación y guardado de nota al navegar, diagnóstico local, fallo y reintento de eliminación, doble envío de formulario. Sin excepciones JS registradas durante este recorrido.

## Alcance y pendientes
La navegación por HTTP/HTTPS en Chromium fue bloqueada por políticas del entorno. No se ha comprobado IndexedDB real, instalación/activación real del service worker, restauración real de una copia, Safari, iPhone/iPad físicos, interacción exhaustiva con todos los botones, lectura PDF avanzada, captura/reproducción audible, voz/IA real, sincronización, pagos reales o seguridad de producción. El análisis y el recorrido no certifican que todos los módulos estén libres de fallos. Los ensayos de datos usaron un espacio temporal/simulado, nunca la biblioteca personal. Las sesiones locales de concentración y las recompensas siguen siendo simulaciones, no créditos cobrables.

## Antes de actualizar
Exporta una copia de seguridad desde Ajustes > Mis datos. Cierra otras pestañas de Kundari, detén el servidor anterior y ejecuta `npm i` y `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start` en la nueva carpeta. Abre la misma dirección `http://127.0.0.1:4173/`. No borres los datos del sitio para actualizar. Mantener el origen y perfil del navegador es importante para conservar IndexedDB. Si falla el arranque, no elimines los datos del navegador; conserva el respaldo y reporta el mensaje. La próxima fase propuesta es 0.53 (perfeccionamiento visual).
