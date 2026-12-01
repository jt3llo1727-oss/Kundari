# Kundari v0.51.0 · Paquete 03 · Bienvenida interactiva
Base acumulativa v0.49.0. Puerto 4173 y espacio de almacenamiento previos conservados.

## 0.50 · Clase de ejemplo
- Nueva clase opcional «Aprender a aprender», con una colección propia, un apunte editable, PDF de una página y WAV narrado mediante voz sintetizada. Los tres segmentos están vinculados al audio y sus marcas de tiempo corresponden a la duración real de los archivos de voz; el apunte se vincula al audio y al PDF.
- Los datos de ejemplo no se cuentan como actividad personal. No se cargan al entrar: se añaden voluntariamente desde Ayuda. Los ejemplos previos se conservan, y se pueden eliminar desde Mi biblioteca → Contenido de ejemplo → Quitar ejemplos, con la confirmación existente. La instalación evita duplicados; ante un fallo revierte las referencias y retira los blobs staged.

## 0.51 · Guía interactiva
- Acceso desde Inicio (tarjeta descartable) y Ayuda, repetible. Diez pasos con la clase instalada; cinco sin instalarla. Resalta botones existentes, permite Aceptar, Atrás u Omitir; al pulsar el botón señalado se avanza después de ejecutar la acción. Si se abre una ventana modal, el recorrido continúa al cerrarla.
- Explica Inicio, biblioteca, apunte, Apuntes vivos, Estudia conmigo, PDF, audio, concentración, chat único y Ayuda. No envía mensajes ni inicia grabaciones automáticamente.
- La guía sigue el tema activo y mueve su panel al otro extremo si estorba el control señalado. Preferencias de finalización almacenadas en el perfil.

## Verificación y limitaciones
- npm run check aprobado; npm test: 543/543 pruebas. Chromium aislado con almacenamiento y solicitudes simuladas, módulos reales y archivos de ejemplo reales: biblioteca vacía, instalación voluntaria, omitir, resaltado, avanzar con Aceptar y botones, apertura de apunte, PDF y ventana de audio, regreso desde Apuntes vivos, avance por concentración y persistencia simulada del estado completado. Capturas de escritorio y móvil.
- El servidor respondió a una solicitud de Python, pero el navegador de este entorno bloquea el acceso HTTP local (ERR_BLOCKED_BY_ADMINISTRATOR). Se conserva una prueba HTTP en tests/welcome510_ui.py para ejecutarla en un entorno que permita el acceso. Falta verificar IndexedDB real, reproducción audible, lector PDF real, Safari y dispositivos físicos. La voz de muestra es sintetizada, no una clase grabada por un docente.
- No se eliminaron archivos del paquete anterior. No implica lanzamiento comercial ni cobro habilitado.

## Ejecutar
npm i
KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start
http://127.0.0.1:4173/
