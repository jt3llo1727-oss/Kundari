# Kundari 0.31.6 · Premium Visual Refinement

Base acumulativa: Kundari v0.31.5. Mismo puerto, almacenamiento y nombres de recursos. Antes de actualizar, exportar respaldo de apuntes y, separadamente, conversaciones y memoria IA.

## Cambios
- Ajustes: navegación por sección, ancho adaptable, créditos actualizados.
- Materias: presentación de las cuatro pestañas, galería y controles de color; se retira la aplicación global de la franja. No cambia el renderizado de tarjetas existentes.
- Editor: selector visual de modalidades, color de títulos compacto, barra con iconos, etiquetas flotantes mediante cursor/foco y mecanismo de pulsación prolongada; separación de barras compacta y ampliada, ocultación de acciones duplicadas detectadas. El modo libre sigue siendo composición en el documento.
- Inicio: refinamiento de las tarjetas y cuadrícula de personalización; no cambia los ajustes guardados.
- Novedades: solo actualización actual; se conservan los datos técnicos históricos en el código. Ayuda: 15 lecciones, recorrido paso a paso y repetición de bienvenida existente.
- Plantillas: tipografía de subtítulos, formulario de velocidad y esquema editable de cavidades cardíacas. Rediseño integral de los 30 diseños pendiente.
- Kairumi y mascotas: sin modificación de sus módulos. Nube, cobros y seguridad de producción pendientes.

## Verificación
- `npm run check`: correcto.
- `npm test`: 348/348. Se actualizaron seis expresiones de caché que exigían 0.31.5 y dos expectativas de número de lecciones (12 a 15), manteniendo sus comprobaciones originales.
- `python tests/refinement316_isolated.py`: Chromium con módulos reales y almacenamiento simulado. Ajustes, materia, eliminación de opción global, selector de hojas, etiqueta de negrita, barra ampliada, ayuda y recorrido de tutorial verificados.
- No se ha probado Safari, Apple Pencil físico, pulsación prolongada en dispositivo táctil, IndexedDB real, todas las combinaciones de ubicación de barras o eliminación exhaustiva de duplicados. Los cambios en Inicio y las dos plantillas requieren revisión visual individual. No se afirma que el rediseño de las 30 plantillas o el refinamiento de fondos esté terminado.

## Arranque
`KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`

http://127.0.0.1:4173/
