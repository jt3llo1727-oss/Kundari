# Validación · v0.21.5

- `npm run check`: aprobado.
- `npm test`: 216/216 pruebas anteriores, actualizadas únicamente las expectativas de caché de versión.
- `python tests/editor215_isolated.py`: aprobado en Chromium. Se usaron las interfaces reales con almacenamiento simulado y un WAV de cabecera como fixture, no una sesión real del usuario. Comprueba edición integrada sin modal, edición y adición de hoja, alternancia de vistas sin pérdida del texto, tarjeta de audio persistente, creación del control de audio local, exclusión de ese control durante la impresión, paleta y barras superior/lateral.
- Pendientes de comprobación manual: Safari y macOS, IndexedDB real, reproducción audible con archivos propios, salida final de PDF e impresión física, undo/redo y selección compleja entre hojas, documentos muy largos, opciones de tarjeta y mascotas en uso prolongado. El módulo de ayuda anterior y las herramientas previas se conservan en el código. No se modificó la base de datos ni se añadieron dependencias npm.
