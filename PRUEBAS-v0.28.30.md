# Kundari v0.28.30 · Creative Master Studio
Base: ZIP completo v0.28.27. Sin cambios de mascotas, Kairumi, almacenamiento de cuenta ni puerto.

## Etapas
- 0.28.28: 11 opciones de fuente de sistema en lienzo, texto curvo de una línea, mayúsculas/minúsculas, interlineado, subrayado/tachado y solo contorno; sombra y degradado anteriores conservados. Inspector del bloque de texto añade fuente, caso, decoración y sombra. Las fuentes dependen de disponibilidad del sistema; no se descargan fuentes.
- 0.28.29: 16 diseños vectoriales originales con buscador. Etiquetas, cintas, marcos, hojas botánicas, stickers, sellos y separadores. Se insertan como objetos editables, no como imágenes planas. Usan propiedades y capas anteriores. Los motivos de cinta tienen rayas fijas; marcos son contornos.
- 0.28.30: en lienzo integrado, estilográfica y lápiz, línea recta y elipse por arrastre, borrador de trazo completo o parcial, lazo y movimiento de tinta, opacidad, reconocimiento opcional de líneas/elipses, reglas visuales en píxeles y presión Pointer Events en equipos compatibles. Deshacer/rehacer. El editor de tinta independiente permanece intacto.

## Validación
- npm run check: correcto.
- npm test: 289/289.
- Chromium en escritorio, módulos reales mediante import map de blobs, almacenamiento simulado: 16 recursos y búsqueda, insertar washi, fuente y mayúsculas del bloque, texto curvo y subrayado, reglas, trazo recto, lazo, movimiento, borrador, deshacer, reabrir y exportar HTML sin controles. Sin errores de página en esa prueba.
- No se validaron iOS/Safari/Android, almacenamiento IndexedDB real, presión física del lápiz ni fidelidad PDF/DOCX.

## Límites
El lienzo sigue siendo una región editable de la nota. Texto curvo solo en una línea. Sin importación de fuentes, catálogo extensivo, textura real de grafito ni reconocimiento de escritura. Regla y elipse son herramientas de trazado, no instrumentos físicos rotables. Reconocimiento heurístico limitado a líneas y elipses. Exportación HTML probada; no se declara compatibilidad total con Word/PDF. Guardar copia de los apuntes antes de actualizar.
