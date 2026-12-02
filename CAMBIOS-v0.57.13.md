# Kundari v0.57.13 · Refinamiento visual

Base: v0.57.12. Conserva Inicio, barra superior híbrida, fondos, widgets, fotografías de perfil, materias, claves de almacenamiento, lógica de sincronización y permisos.

- Ventanas compartidas: fondo atenuado, bordes suaves, controles de cierre proporcionados y espaciado adaptable. Las ventanas especializadas mantienen sus dimensiones propias.
- Formularios compartidos: Cancelar y Crear/Guardar juntos en una fila adaptable; se retira el pie de cierre redundante. Cancelar no ejecuta el guardado. Se conserva Escape y el acceso de cierre superior.
- Menús Más herramientas y contextuales de biblioteca/apuntes: filas legibles, iconos proporcionados, separación de acciones destructivas, estados de foco visibles y un único cierre superior.
- En celular, los diálogos comunes se abren desde la parte inferior, respetando el espacio seguro. En escritorio, Más herramientas se presenta centrado y con ancho proporcionado.
- Controles de preferencias: ajuste de bordes y estados de interruptores con los colores del tema. Animaciones breves con respeto a movimiento reducido.
- Metadatos y caché actualizados. Sin migraciones de datos ni cambios de autorización.

## Comprobaciones

- `npm test`: 730/730; se actualizaron únicamente las expectativas de metadatos de versión.
- `npm run check`: correcto; `node --check public/unified3310.js`: correcto.
- `python tests/polish5713_isolated.py`: Chromium aislado con almacenamiento simulado; formulario visible dentro del viewport a 320, 390, 760, 1024 y 1440 px; botones de al menos 44 px, cancelar sin guardar, guardar una vez, menú Más herramientas con cierre único, reducción de movimiento y sin errores de página.
- Pendiente: auditoría individual de todas las ventanas especializadas y módulos, Safari/dispositivos físicos, sincronización real en Render. No incluye el rediseño de editor ni las animaciones propias de Kiremi.

## Actualización

Desde v0.57.12, ejecutar `git apply --check Kundari-v0.57.13.patch.txt` antes de aplicar el parche. Revisar `git status --short` y `npm test`. No cambiar repositorio ni URL de producción. El ZIP contiene código, no copias de los datos privados.
