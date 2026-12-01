# Verificación de Kundari v0.14
- Base: ZIP completo v0.13; no nuevas dependencias npm. Se conserva el esquema de almacenamiento, origen y servidor.
- `npm run check`: comprobación sintáctica.
- `npm test`: 177 pruebas, cinco nuevas sobre migración de proyectos multipágina, degradado seguro, máscaras, grupos y plantillas.
- `python tests/free_canvas_isolated.py`: regresión del lienzo original, capas, arrastre, rotación, bloqueo, historial, reapertura, inserción PNG y vista móvil.
- `python tests/creative2_isolated.py`: prueba Chromium con módulos de producción y almacenamiento simulado: degradado, grupo, movimiento por teclado, desagrupar, páginas, duplicar, reordenar, plantillas, presentación, reapertura, descarga PNG e inserción.
- No se prueba Safari, IndexedDB real, caché offline ni presión táctil. Máscaras verificadas en SVG por prueba unitaria; exportación específica con imagen importada pendiente. Se mantienen todos los archivos de pruebas anteriores.
