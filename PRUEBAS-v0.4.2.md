# Verificación v0.4.2
- `npm run check`: correcto.
- `npm test`: 82/82 aprobadas; se actualizó la expectativa del identificador de caché a v0.4.2.
- `python tests/toolbar_isolated.py`: pasó el formato, las tres ubicaciones, el enfoque y la navegación en cuatro anchuras durante el desarrollo.
- `python tests/ribbon_distribution_isolated.py`: aprobado en Chromium con almacenamiento simulado. Cinco categorías, dos ubicaciones y cinco anchuras (390, 768, 1024, 1280, 1440 px), sin controles recortados horizontalmente ni cambios en el HTML de la nota. Verificación de altura de la barra superior en escritorio.
- `python tests/creative_isolated.py`: aprobado, bloques, estilo, columnas, plantillas, stickers, zoom y reapertura.
- Captura de la barra Insertar obtenida del código real en DOM aislado, con nota de ejemplo y Hoja completa. No es captura de Safari.
- No se verificaron Safari, IndexedDB real, actualización del service worker en el dispositivo, PDF especializado ni cobros reales. No se cambió el motor de paginación horizontal ni los datos del usuario. Los cobros siguen en demostración.
