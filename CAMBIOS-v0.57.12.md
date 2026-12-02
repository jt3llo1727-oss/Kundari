# Kundari v0.57.12 · Tu mente, tus reglas

Base: v0.57.11. El proyecto conserva las claves de almacenamiento, el servicio de cuenta, la sincronización, los permisos, los diseños de materias y la distribución de Inicio.

- La fotografía privada existente (`photo531`) aparece en la parte inferior de la barra lateral. Si no hay foto se usan iniciales. El acceso abre Mi perfil, también en espacios locales y en el modo lateral de iconos. Cambiar o quitar la foto actualiza el avatar mediante el renderizado existente. Kiremi permanece en Mi pequeño mundo y sus widgets, separado del avatar.
- Galería visual en Fondo de Inicio: Aurora, Lunaria, Laurea, Serena, Eterna y Oniria. Son ilustraciones vectoriales originales generadas localmente, con colores derivados de cada ambiente y de la paleta seleccionada; no se descargan de internet. Se conservan los fondos anteriores y la imagen propia.
- Acabados opcionales para las tarjetas neutras de Inicio personalizado: Original, Cristal suave y Editorial. No alteran el orden, tamaño o tipo de widget. Restablecer recupera el original. La preferencia nueva es opcional y no requiere migración de datos.
- Ajuste de contraste del texto de la cabecera sobre el fondo personalizado, manteniendo la franja transparente. Se calcula una veladura gradual del fondo; no se añade una barra opaca. Transiciones breves en los controles nuevos y respeto a reducción de movimiento.
- Actualización coherente de metadatos y caché de servicio. No se han cambiado las reglas de sincronización o de autorización.

## Comprobaciones

- `npm test`: 730/730. Cuatro pruebas nuevas; las referencias de versión de las pruebas previas se actualizaron, sin eliminar casos.
- `npm run check`: correcto.
- `python tests/polish5712_isolated.py`: Chromium aislado con almacenamiento simulado. Foto de perfil: iniciales, importación y eliminación; selección de Aurora, acabado editorial, preservación de widgets, franja transparente, cambio a Estudio, importación de imagen propia y restablecimiento. Tamaños 320, 390, 760, 1024 y 1440 px.
- No se ha verificado Safari/iOS físico, sincronización real entre cuentas y dispositivos en Render ni rendimiento de producción. No se han renovado las animaciones propias de Kiremi ni todos los menús y ventanas; siguen siendo trabajo pendiente. Las ilustraciones no son reproducciones de los conceptos gráficos previos.

## Actualización

Desde v0.57.11: `git apply --check Kundari-v0.57.12.patch.txt` y, solo si pasa, `git apply Kundari-v0.57.12.patch.txt`. Revisar `git status --short`, `npm test` y el diff antes de confirmar. Mantener el repositorio y la URL actuales. El ZIP contiene código, no una copia de los datos privados de los usuarios.
