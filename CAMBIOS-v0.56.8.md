# Kundari 0.56.8 · Correcciones de auditoría
Base acumulativa: 0.56.7, paquete 24. Sin migración destructiva de datos ni cambios en el almacenamiento de cuentas.

- Recuperación del modo Enfoque y herramientas ocultas mediante botón visible y Escape.
- Tamaño de fuente en puntos (6–144), entrada y lista de tamaños frecuentes.
- Biblioteca tipográfica compacta en filas, búsqueda, filtros, favoritos, muestra e importación conservadas.
- Apuntes sin carpeta: sección plegable al comienzo de Mi biblioteca, movimiento explícito con descendientes. No se altera el diseño de las materias.
- Añadir hoja diferenciada de nueva página y subpágina. Botón al final y acceso Insertar. Desde vista continua, añadir hoja cambia a vista vertical; la vista libre conserva su comportamiento anterior.
- Más herramientas abre un menú por propósito; Formato y bloques tiene búsqueda y categorías plegables. La barra completa original sigue disponible como alternativa.
- Márgenes y tamaño en Diseño: vista previa, presets y valor uniforme de 5–35 mm, tamaño y orientación. No incorpora márgenes independientes por lado.
- Importador del editor con cuatro alternativas explicadas; ventanas de tipografías, formato avanzado, márgenes e importación con ancho adaptable. No se rediseñaron todos los diálogos especializados.
- Color de tinta por papel, separado del tema exterior. No cambia colores de texto elegidos manualmente.

## Validación
691 pruebas de Node, comprobación de sintaxis y prueba Chromium aislada con almacenamiento simulado (tamaño 21 pt sobre selección, Escape, dos hojas, guardar márgenes, catálogo y anchura móvil, búsqueda avanzada, opciones del importador, mover un apunte conservando texto). Ver `tests/audit568_browser.py`.
Pendiente: confirmar en Safari de la usuaria, probar tamaños con texto sin selección y distintos formatos, paginación automática de documentos complejos, importación/exportación real y revisión individual de otras ventanas. No se activan cobros ni servicios externos.

## Actualizar
Exportar respaldo antes de cambiar versión, detener servidor anterior, descomprimir, abrir la nueva carpeta, `npm i`, `npm run start:ia:cel`. Mantener la URL habitual y no borrar datos del navegador.
