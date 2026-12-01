# Kundari v0.32.10 · Professional Workspace
Base acumulativa: Kundari-v0.32.6.zip. Se conserva la estructura existente, el puerto 4173 y todos los módulos previos. Respalda tus datos antes de actualizar y cierra las pestañas anteriores para renovar la caché.

## Implementado
- Favoritos de todos los tipos de contenido que aparecen dentro de un espacio, filtro Favoritos y fijado arriba. Los apuntes usan su atributo favorito preexistente; otros elementos y fijado usan preferencias locales. No se añade una pantalla de favoritos global para todos los tipos.
- Deshacer el último movimiento durante la sesión (compara los campos actuales antes de revertir). Solo restaura ubicaciones y vínculos; conserva las ediciones posteriores de texto. Rechaza cambios de ubicación incompatibles y destinos anteriores inexistentes. Los archivos no se duplican.
- Soltar una tarjeta sobre un contenedor visible del espacio abre el diálogo de movimiento con destino preseleccionado cuando es válido; requiere confirmar. El arrastre entre espacios en la barra lateral y el arrastre táctil no están completados.
- Acceso a la papelera de notas desde el espacio; mueve apuntes y páginas del cuaderno a la papelera existente. Recuperación individual, no universal; no borra archivos ni carpetas desde este nuevo menú.
- Distribución automática opcional: división de párrafos simples de texto a partir de sus límites medidos en la hoja, sin cortar palabras ni widgets. Mantiene el contenido y la selección cuando se divide. No divide párrafos con formato, tablas, imágenes, listas o bloques interactivos; no redistribuye hacia atrás al eliminar texto. Conserva el límite de 80 hojas nuevas por operación.
- Refinamiento de tres plantillas oficiales: cadena funcional cardiovascular, calculadora de compensación en gasometría y ejemplos organizados de exploración física. Conserva las 30 plantillas, sus identificadores y elementos editables. No se incluyen nuevas ilustraciones externas.
- Ajustes visuales acotados a espacios: filtros, menú contextual, navegación, accesibilidad de foco, márgenes y adaptación a pantallas estrechas. No se cambia la distribución aprobada del editor ni Matter Studio. Notificación de versión y caché actualizadas.

## Verificación
- npm run check: aprobado.
- npm test: 381/381 (377 anteriores y 4 nuevas).
- python tests/pro3210_browser.py: Chromium aislado, almacenamiento simulado. Prueba favorito y fijado, soltar sobre carpeta con confirmación, mover un apunte y archivo, deshacer preservando edición posterior, recuperar un apunte de papelera, división de un párrafo largo con cursor en la última hoja y texto completo en DOM y HTML guardado. Sin errores JS observados en el recorrido.
- python tests/pro3210_templates_browser.py: las 30 vistas completas se ajustan al visor en Chromium; zoom, Escape y restauración del foco, prueba del visor a 390 px.

## Pendientes
No es una finalización integral de los cuatro paquetes propuestos. Papelera universal y restauración de cuaderno completa en una operación, arrastre entre contenedores en barra lateral, recuperación de navegación entre sesiones, lienzo libre independiente, arrastre directo de bloques del editor, máscaras, escritura manuscrita, impresión y rediseño individual completo de las plantillas siguen pendientes. Contraste y modernización de toda la aplicación, Safari, iPad/iPhone físicos y almacenamiento real necesitan validación. No se modificaron IA, mascotas, cuentas ni pagos.
