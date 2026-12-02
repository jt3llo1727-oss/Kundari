# Kundari v0.57.14 · Editor premium

Base: v0.57.13. Mantiene el Inicio, personalizaciones, perfil, materias y herramientas previas.

- Pestañas del editor con indicador activo, desplazamiento horizontal y alturas adaptables. Grupos de edición distribuidos a lo ancho en escritorio y desplazables en celular.
- Controles de inserción de 44 px en móvil. Se mantienen las 13 acciones. Se elimina el acceso repetido a herramientas adicionales en las pestañas Diseño, Dibujar y Estudiar, conservando el acceso de la fila de pestañas.
- Se separan las filas del editor para evitar superposiciones en tamaños intermedios; foco de teclado visible y menú de selección refinado.
- Icono de hoja para acciones del documento, distinto al menú general. Se actualiza la guía correspondiente.
- Nuevo diagnóstico local de arquitectura: `npm run audit:local`, sin red ni datos privados. Reporta tamaños de archivos, estimación gzip, número de módulos y el límite actual del piloto de sincronización.
- Metadatos y caché de versión actualizados. No se modifican las claves ni formatos de almacenamiento, autorización, pagos o sincronización.

## Validación

- `npm test`: 730/730. Se actualizan las expectativas de versión, sin retirar pruebas.
- `npm run check`: sin errores de sintaxis.
- `python tests/editor5714_isolated.py`: Chromium aislado con datos simulados; escritura desde título al cuerpo, cinco pestañas en cinco anchos (320, 390, 760, 1024, 1440 px), acceso único a herramientas adicionales y 13 botones de inserción sin colisiones; en móvil 44 px de alto. Conservación del texto y ausencia de errores de página durante el recorrido.

## Evaluación técnica y próximos pasos

El piloto conserva un límite de 1 MiB por solicitud; no se aumenta sin diseñar almacenamiento incremental y resolución de conflictos. La IA y pagos del piloto Render continúan deshabilitados. Las mediciones locales son una línea base, no una optimización efectiva ni tiempos de carga medidos. Pendientes: sincronización real, optimización progresiva, IA de nube con límites de gasto y privacidad, auditoría de seguridad, Safari físico y monetización de producción. Se conserva la ruta acordada hacia beta privada y lanzamiento. No se despliega automáticamente.
