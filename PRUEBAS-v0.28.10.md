# v0.28.10 · Flexible Workspace (biblioteca visual)

Base aprobada: archivo original v0.28.9. Se reaplicaron los cambios funcionales de organización de la iteración anterior y se sustituyó la vista previa plana por miniaturas del documento formateado, con tres estilos por apunte, controles contextuales y diseño ligero. Los datos de muestra usados en las pruebas no forman parte de los datos iniciales de la aplicación.

## Verificación ejecutada
- `npm run check`: correcto; se comprobó de nuevo la sintaxis de app.js y sw.js tras la revisión final.
- `npm test`: 251/251 pruebas aprobadas.
- `python tests/flexible2810_isolated.py`: aprobado en Chromium con módulos reales y almacenamiento simulado. Prueba seis vistas, tabla HTML real, imágenes, texto formateado, selección y persistencia simulada de estilo de miniatura, tamaños, etiquetas, agrupación, favoritos, arrastre, cuadernos y subcuadernos, y ancho móvil.
- Capturas reales de esta ejecución con apuntes de ejemplo.

## Límites
Las miniaturas representan un fragmento saneado y estático, no una réplica pixel a pixel del editor ni de elementos interactivos. Las imágenes compatibles son las que el editor admite como datos incrustados y las portadas locales admitidas. El arrastre reordena dentro de un grupo y estado de favorito; no es un lienzo libre. Pendientes: Safari real, IndexedDB real en navegador y pruebas táctiles. No se modifican servidor, editor como módulo independiente, esquema IndexedDB ni URL local. Se usa el mismo origen http://127.0.0.1:4173/; actualizar requiere sustituir el código local y reiniciar el servidor. Realizar respaldo previamente.

## Revisión Materias y Recientes
Base: Biblioteca visual v0.28.10. No cambia la versión ni la URL del servidor. Las materias y temas conservan sus IDs, jerarquía y datos. Tarjetas editoriales con temas o apuntes reales, colores e imágenes personalizadas; la antigua decoración de lomo se interpreta como acento superior en la tarjeta, no como un libro. La configuración de portada original sigue disponible. Recientes tiene lista compacta y miniaturas opcionales; puede ocultarse desde Personalizar Inicio.

- `npm run check` y `npm test`: correctos (251 pruebas).
- `python tests/materias2810_isolated.py`: aprobado; materias, temas, navegación, conteo de apuntes descendientes, favoritos, selección de miniaturas/lista, persistencia simulada y móvil.
- `python tests/flexible2810_isolated.py`: regresión aprobada con selectores actualizados a las tarjetas de materias.
- Capturas del código real con datos ficticios y almacenamiento simulado, sin integrar ejemplos en el proyecto. Navegación HTTP de Chromium restringida en este entorno; no se verificó IndexedDB real ni Safari.
