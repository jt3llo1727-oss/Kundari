# Kundari 0.99.29 — Espacio de edición y recorte visual

Base: ZIP Kundari-main-3, versión 0.99.28. No se cambia el servicio, las claves de almacenamiento ni el contenido de los apuntes existentes.

- Cinco pestañas distribuidas de manera uniforme en escritorio; paneles izquierdo (inserción) y derecho (propiedades/vista), con buscador y cierre. Se reutilizan las herramientas existentes; en pantallas estrechas los controles se desplazan horizontalmente. La cinta se puede contraer.
- Acceso a separadores desde Insertar y el panel de elementos; atajo `---` + Enter en párrafos sencillos. Se mantienen los estilos de separadores existentes.
- Barra de acciones de bloque bajo un acceso compacto contextual. Se oculta la franja informativa redundante de papel; sus opciones siguen en configuración. Se amplía el ancho de lectura continua y se mantiene la opción de ajustar al ancho para hojas.
- Menú Documento situado en capa superior cuando el navegador soporta Popover API; cierre al pulsar fuera. Alternativa CSS fija en navegadores sin esa API, sin validación física en Safari.
- Recuperación de desplazamiento y selección por nota en memoria durante el renderizado, cuando la estructura permite recuperar el cursor. No es almacenamiento permanente entre sesiones; no se garantiza el mismo cursor tras transformaciones que destruyan su nodo.
- Recorte de imagen por arrastre de bordes y esquinas; mover área, ajustar con flechas, restablecer, cancelar o aplicar. Guarda PNG, conserva deshacer/rehacer. No se garantiza recorte de imágenes remotas sin permiso CORS. GIF se convierte en fotograma fijo. Se conserva el ancho visual configurado y se ajusta la altura proporcionalmente.
- Estudios de cuadernos y carpetas: portada y colores separados en el flujo de diseño, patrones con rótulos completos, tamaños de vista previa conservados. No se reemplazan patrones ni portadas.

## Validación
- npm run check y npm test: 841 pruebas, sin fallos en esta ejecución local.
- Chromium aislado, almacenamiento simulado: pruebas existentes de pegado, historial, plantillas y cuadernos; prueba nueva `python tests/workspace9929_isolated.py`: cinco pestañas de ancho equivalente, búsqueda y apertura de separadores, paneles, contracción de cinta, menú Documento, arrastre de recorte 400×200 a 300×200, deshacer a 400×200, desplazamiento 800→800 tras render, vista previa grande sin invadir colores.
- No se probó en Safari/iPhone físicos, ni sincronización real de cuentas, ni todos los tamaños o acciones de edición. Compartir mediante enlaces con colaboración multiusuario sigue pendiente: requiere autorización y sincronización de servidor. No se añaden botones ficticios de compartir. No se garantiza fidelidad absoluta del portapapeles de terceros.
