# Pruebas v0.28

- `npm run check`: sintaxis de módulos.
- `npm test`: 248 pruebas aprobadas; se actualizaron únicamente seis expectativas de versión de caché para v0.28.
- `python tests/professional28_isolated.py`: Chromium real con almacenamiento simulado. Comprueba cambio de estilo de portada y símbolo, persistencia, ajuste por slider y arrastre real de separación, conservación de contenido de las dos columnas, edición de tarjeta con conservación de negrita, ajuste de ancho de imagen y ausencia de errores de JS en esa ruta. Capturas con datos de ejemplo.
- No se verificó Safari, IndexedDB real, exportación DOCX de nuevas proporciones ni proveedores reales. La prueba visual no sustituye una prueba manual completa de todos los módulos.
