# Notebook Studio · Pauta personalizable

Base: v0.28.14 Notebook Studio Hojas. Se preservan el enlace, la versión y el contenido de las páginas.

- Medidas de 3 a 20 mm, paso de 0.1 mm, a escala CSS de 96 px/pulgada. No equivalen necesariamente a milímetros físicos de la pantalla.
- Rayado usa la separación vertical; cuadrícula y puntos usan ambas dimensiones. Alineación opcional de texto normal con la pauta. Cuando la fuente requiere más espacio, se utiliza un múltiplo entero de la altura de la fila.
- La primera página existente no se modifica por defecto. Nuevas páginas y subpáginas heredan medidas del cuaderno; las plantillas pueden guardarlas. También se pueden ajustar por página en Papel y color o Guía de escritura.
- 263/263 pruebas Node; npm run check aprobado. Prueba de interfaz Chromium con módulos reales y almacenamiento simulado: vista previa, 5 × 8 mm, herencia, aplicación explícita, puntos de 3 mm, interlineado múltiplo, vistas continua, vertical y horizontal.
- Pendientes: Safari, IndexedDB real, exportación y alineación universal de títulos, fuentes mezcladas, imágenes y tablas complejas. No se promete ajuste de todos los bloques enriquecidos a la pauta.
