# Verificación v0.4.6
- `npm run check`: correcto.
- `npm test`: 106/106 aprobadas (98 anteriores + 8 del modelo de tinta).
- `python tests/ink_isolated.py`: aprobado. Trazo, borrado parcial y completo, lazo, desplazamiento, tamaño, duplicación, deshacer/rehacer, reapertura, descarga PNG, inserción y móvil, panel plegable. Captura obtenida de la interfaz en Chromium.
- `python tests/craft_isolated.py`: aprobado. Regresión de bloques, comando /, desplegables, subpáginas, enlaces y notas diarias.
- `python tests/free_canvas_isolated.py`: aprobado. Regresión del lienzo creativo.
- Las pruebas de interfaz usan código de producción con almacenamiento simulado. No equivalen a verificar Safari, Apple Pencil, IndexedDB real, service worker o todos los flujos anteriores. El motor de PDF y cobros reales mantienen sus límites previos.
