# Workspace Polish · 0.28.7

- `npm run check`: aprobado.
- `npm test`: 251/251, incluidas pruebas HTTP de promociones anteriores.
- `python tests/workspace287_isolated.py`: PASS. Inicio en 1440, 1024 y 390 px sin desborde horizontal del documento; Recientes/Mi día juntos en escritorio y apilados en móvil; widgets opcionales al ancho disponible; 6 enlaces internos de Ajustes; apertura de 10 módulos y acceso a Inicio.
- `python tests/editor285_isolated.py`: PASS. Regresión de edición, vistas, galería, subpáginas, 5 posiciones de herramientas, Inicio fijo con 40 cuadernos; alineación de barras y documento exacta en 1440, 1280, 1024 y 768 px. En esta ejecución se redirigieron las capturas a /tmp para no sobrescribir las de 0.28.5.
- `python tests/promotions_isolated.py`: PASS. Administración, emisión, canje, historial y rechazo de segundo uso con adaptador simulado; captura redirigida a /tmp.
- Las pruebas de UI usan Chromium con almacenamiento simulado; las capturas de Inicio contienen apuntes y cuadernos de ejemplo que solo existen en la prueba. No se prueba Safari ni el navegador de la usuaria. No se ha rediseñado o validado cada flujo individual, ni se añade alojamiento, cobros o licencias comerciales.
