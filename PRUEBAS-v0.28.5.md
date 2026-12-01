# v0.28.5 — Visual Controls
- npm run check y npm test: 248/248 pruebas automatizadas aprobadas.
- `python tests/editor285_isolated.py`: prueba acumulativa en Chromium con almacenamiento y proveedor de IA simulados. Verifica formato, acento, subpáginas, papel, columnas, cambios de vista, las cinco pestañas y navegación por teclado, menú de exportación, las cinco posiciones sin cambiar HTML de la nota, Inicio accesible incluso tras desplazar 40 cuadernos. Bordes de formato, inserción y hoja coinciden a 1440, 1280, 1024 y 768 px; editor visible a 390 px.
- Sin nuevas dependencias, esquema de datos, cambios en el servidor ni inserción de contenido de demostración en datos reales. La preferencia de posición añade valores left y bottom; top y side se conservan.
- Las miniaturas representan el contenido de las plantillas incorporadas. Exportación mantiene las capacidades anteriores; no se agrega un nuevo motor DOCX/PDF.
- Pendiente: Safari, IndexedDB real, verificación manual de cada módulo y descarga/impresión real en Mac. Las posiciones laterales se adaptan a la parte superior en pantallas estrechas. La inferior aparece debajo del documento.
