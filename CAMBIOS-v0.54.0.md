# Kundari 0.54.0 — Editor editorial

Actualización acumulativa de 0.53.9. Mantiene la dirección local y la estructura de datos existente.

- Título editable sobre la primera hoja, guardado como nombre del apunte. Estilo del título configurable desde los tres puntos (familia, tamaño, color y alineación).
- Ruta jerárquica en el encabezado: volver a la página superior, abrir antecesores y salir a la biblioteca son acciones distinguibles.
- Selector compacto de apuntes abiertos, con apertura, cierre y reordenación mediante arrastre en escritorio; adaptación móvil mediante menú. Sustituye las pestañas voluminosas por decisión de diseño.
- Elimina la fila independiente del nombre y agrupa acciones en los tres puntos; conserva las categorías y herramientas existentes, Apuntes vivos, Estudia conmigo, papel, fondo, exportación y barra de estado inferior.
- Ajuste inicial al ancho en móvil para hojas paginadas cuando no hay zoom manual; el usuario conserva el control del zoom.
- Guía interactiva actualizada para el título y el menú.
- Conserva identidad gráfica, datos, demás módulos, y puerto 4173. Caché offline versionada.

## Verificación

- `npm test`: 593 de 593 pruebas superadas (se actualizaron únicamente las expectativas antiguas de la versión de caché en las pruebas existentes).
- `npm run check`: correcto.
- `tests/editor540_ui.py`: prueba Chromium aislada con almacenamiento simulado; título guardado sin duplicar el HTML, regreso desde subpágina, selector, estilo del título, acceso a papel/exportación, herramientas de estudio, móvil y las tres modalidades de hoja. Sin excepciones JS en ese recorrido.
- En ventana de 1440 × 1050 con el mismo contenido y estado, área desplazable del documento: 834 px (0.53.9) → 870 px (0.54.0). La barra de estado permanece de 29 px.

## Límites

El diseño se adapta a la interfaz real, no reproduce literalmente el concepto gráfico. La tipografía personalizada del título en la hoja no se incorpora necesariamente en todos los formatos de exportación; no se ha probado la fidelidad de las exportaciones ni en iPad/iPhone/Safari físicos. El sitio público, las cuentas y las recompensas reales no se modifican en esta versión. Mantener un respaldo de los datos antes de sustituir una instalación.
