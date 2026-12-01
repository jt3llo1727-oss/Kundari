# Pruebas v0.4.5
- `npm run check`: sintaxis aprobada.
- `npm test`: 98/98 aprobadas, incluidas cuatro pruebas nuevas de comandos, IDs, orden y nota diaria.
- `python tests/craft_isolated.py`: PASS en Chromium con almacenamiento simulado; reordenar con flechas, duplicar, menú /, desplegable, subpágina, vínculos entrantes y nota diaria única.
- `python tests/free_canvas_isolated.py`: PASS en Chromium con almacenamiento simulado; regresión del lienzo, capas, arrastre, rotación, bloqueo, historial, reapertura, inserción PNG y vista móvil.
- Se actualizó la versión esperada del caché en la prueba de mascotas y la lista de módulos en los harnesses aislados.
- No se verificó arrastre de bloques con interacción real, Safari, exportación de nuevas estructuras, IndexedDB real ni la colaboración. Las pruebas de bloques por flechas sí pasaron.
