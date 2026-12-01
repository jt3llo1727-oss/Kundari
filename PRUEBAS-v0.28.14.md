# Notebook Studio · v0.28.14
Base: v0.28.13 Identity-Mosaico aprobada. Misma URL local y esquema de almacenamiento.

- Portadas: lino, piel, papel, encuadernación clásica, espiral y costura, subtítulo, etiqueta clásica/minimalista/dorada y sticker.
- Diseños reutilizables: hasta 30 por perfil local; guardan apariencia, no títulos ni contenido de los apuntes.
- Páginas: marcadores y separadores; el editor existente se abre sin cambios.
- Duplicación de cuaderno: copia páginas, contenido y portada, genera identificadores nuevos y reasigna vínculos internos entre esas páginas. Los recursos de biblioteca externos siguen siendo compartidos; no duplica archivos, tarjetas de estudio o audios asociados.
- Las opciones nuevas son opcionales; portadas existentes conservan sus valores predeterminados.

## Verificación
`npm run check`: correcto. `npm test`: 257/257. `python tests/notebook_studio_isolated.py`: correcto en Chromium con almacenamiento simulado (portadas, plantilla, marcador, separador, duplicación y apertura del editor).
Pendiente: Safari, IndexedDB real, recursos adjuntos en duplicaciones complejas. No se cambia el servidor ni el editor, no se modifica el diseño de las mascotas. Antes de instalar, respaldar los datos.
