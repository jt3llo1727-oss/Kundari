# Notebook Studio — pantalla completa y tema lateral

Base: Kundari-v0.28.14-Notebook-Studio-Refresh.zip. Misma versión, misma URL local, sin cambios de esquema de datos.

- Studio ocupa el área a la derecha de la barra lateral; en pantallas estrechas se adapta a una columna. La navegación lateral queda visible pero el diálogo modal impide navegar hasta aplicar o volver.
- Portada Composition con patrón continuo y marco ornamental; las páginas y portadas conservan los ajustes guardados. Las vistas Lomo, Perspectiva y Páginas son simulaciones CSS, no modelos 3D.
- Acciones en el encabezado; Guardar como plantilla abre el campo de nombre y Aplicar diseño guarda los cambios.
- La barra lateral sigue el color principal en temas claros y el panel oscuro en temas oscuros. Se calcula color de texto contrastante. La previsualización de colores de Ajustes refleja la regla.
- `npm run check` y `npm test`: 257 pruebas aprobadas.
- Chromium: prueba de interfaz con módulos y recursos locales cargados en memoria y almacenamiento simulado; verificado que la portada se guarda, las plantillas se crean, las vistas cambian y el menú responde a los temas borgoña, salvia, lavanda, océano, oscuro y personalizado. El navegador del entorno bloqueó la navegación HTTP (ERR_BLOCKED_BY_ADMINISTRATOR); faltan Safari, IndexedDB y una prueba de servidor real.
