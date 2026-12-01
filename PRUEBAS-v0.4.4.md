# Pruebas de v0.4.4
- `npm run check`: sintaxis correcta.
- `npm test`: 94/94 pruebas Node aprobadas; incluye normalización, capas, SVG y selección.
- `python tests/free_canvas_isolated.py`: pasa en Chromium con módulos de producción y almacenamiento simulado. Comprueba ejemplo, añadir objeto, rotación, arrastre, bloqueo, reordenamiento, historial, reapertura, conservación del HTML anterior, inserción PNG y visibilidad móvil. Captura tomada durante la prueba.
- Pendiente: Safari, IndexedDB real, exportaciones PNG/SVG descargadas e importación de imágenes mediante selector de archivos en el navegador real; no se afirma que se hayan probado todos los flujos de versiones anteriores de extremo a extremo. Los harnesses anteriores documentan pruebas históricas y algunos requieren actualizar sus listas de módulos.
