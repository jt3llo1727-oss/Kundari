# Kundari v0.28.1 — comprobaciones de entrega

Base: ZIP v0.28. Referencia: `referencias/editor-aprobado-v0.28.1.png` (última propuesta visual). Los ejemplos de Cardiología son datos creados únicamente por el script de prueba y no se instalan en el producto.

## Resultados ejecutados
- `npm run check`: aprobado.
- `npm test`: 248/248, sin fallos.
- `python tests/editor281_isolated.py`: aprobado en Chromium. Barra compacta visible; cinta anterior oculta hasta petición; negrita sobre texto seleccionado, tamaño de fuente mediante control proxy, acento persistido, subpágina y enlace, acceso desde árbol lateral, cambios continuo/vertical/horizontal, conservación de contenido, herramientas anteriores y colocación lateral. Capturas de escritorio y móvil.
- `python tests/professional28_isolated.py`: aprobado. Cuaderno, portada e icono, redimensionamiento de columnas por control y arrastre, edición de Cards e imágenes.
- `python tests/modern26_isolated.py`: aprobado. Se adaptaron los pasos de navegación para abrir la nueva sección de herramientas (sin retirar las aserciones de regresión); modos, favoritos, subpáginas, colecciones, contenido, navegación por módulos y móvil.
- Los 223 identificadores de `case` del app.js anterior permanecen.
- Se conserva el namespace `kundari-local-v1`; no hay cambio de schema de almacenamiento ni de formato de respaldo.

## Alcance y limitaciones
Pruebas de navegador con almacenamiento y proveedores simulados; no certifican Safari, IndexedDB real, impresión real, todos los controles individuales, Ollama ni Brave Search. La cinta lateral anterior se conserva, la nueva barra de referencia es superior. La captura real no reproduce cada ilustración o contenido de la maqueta, ni introduce una plantilla médica obligatoria. No se añade un motor de texto/imagen libre ni modelos 3D. El código de actualización no migra automáticamente los archivos privados del servidor desde otra carpeta; respaldarlos antes. Las capturas de prueba no son datos de usuario.
