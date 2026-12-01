# Pruebas v0.28.9
- npm test: 251/251; npm run check: aprobado.
- python tests/home289_isolated.py: cuatro vistas, orden alfabético, tamaño de portadas, orden de secciones, preferencias separadas, persistencia con almacenamiento simulado, ausencia de desbordamiento horizontal en 1024 y 390 px; Chromium.
- No se probó Safari ni IndexedDB real. No hay arrastre libre de widgets; se utilizan flechas para el orden.
- Se mantienen las rutas y archivos anteriores, con cambios acotados a interfaz de Inicio/cuadernos, estilos, versión y documentación.
