# v0.28.3 — Visual Editor
- `npm run check`: aprobado.
- `npm test`: 248/248 pruebas aprobadas.
- `python tests/editor283_isolated.py`: aprobado. Chromium con almacenamiento simulado; pruebas de negrita, tamaño, colores, subpáginas y relaciones, herramientas avanzadas, tres vistas, barra lateral, galería, aplicación de papel, inserción de columnas 70/30 y alineación sin expansión. Capturas de escritorio y móvil con contenido ficticio.
- La galería de plantillas usa miniaturas esquemáticas, no renderizados exactos; la inserción utiliza comandos previos.
- Sin migraciones de datos ni cambios en el servidor. Pendiente Safari, IndexedDB real, dispositivos táctiles reales y validación exhaustiva de toda funcionalidad. No se modifica el contenido de los documentos existentes, pero se ajusta el estilo de presentación en vista continua sin guías.
