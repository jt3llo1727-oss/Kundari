# v0.28.4 — Workspace Alignment
- npm run check: aprobado.
- npm test: 248/248 pruebas aprobadas.
- python tests/editor284_isolated.py: aprobado. Chromium con almacenamiento simulado. Formato, color, subpáginas, árbol lateral, vistas, barra lateral, galería, papel y columnas. Los bordes de formato, inserción y hoja continua coinciden a 1440, 1280, 1024 y 768 px, sin desbordamientos horizontales en esos controles; a 390 px se verifica que el editor y barra siguen visibles.
- Los archivos históricos permanecen; los controles rápidos duplicados fueron reunidos en una ubicación, las herramientas avanzadas permanecen. No se modifica el esquema de datos ni se agrega contenido de ejemplo a los apuntes del usuario.
- Pendiente: Safari, IndexedDB real, distintos anchos de barra lateral, evaluación con usuarios y galerías avanzadas. La referencia gráfica no es una captura de la aplicación; no se replica su contenido ilustrado.
