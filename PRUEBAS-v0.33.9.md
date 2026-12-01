# Kundari 0.33.9 · Library & Academic Experience

Base exacta: Kundari-v0.33.8.zip. Mismo puerto 4173, sin cambio de esquema de almacenamiento ni del motor Kairumi/Kiremi. Los nuevos metadatos de etiquetas, total de páginas y ancho dividido son opcionales.

- Biblioteca compacta: filtros de formato, etiquetas editables, búsqueda por etiqueta y acentos, lecturas recientes, progreso cuando el lector conoce el total, miniaturas en memoria para imágenes y PDF con PDF.js instalado.
- Lector: navegación por páginas y marcadores cuando el total es conocido, reproducción de audio local si el navegador admite el códec.
- Vista dividida: ancho ajustable 30–70 %, búsqueda de apuntes, cambio de apunte conservando ediciones; en pantallas estrechas se apila.
- Accesos a centro de estudio, agenda y comunidad existentes.

## Verificación
- `npm run check`: correcto.
- `npm test`: 406/406 (incluye cinco pruebas nuevas; se actualizó la comprobación del nombre de caché).
- `python tests/library339_browser.py`: correcto en Chromium con almacenamiento simulado y datos de demostración. Verificó filtros, búsqueda, etiquetas guardadas, miniatura de imagen, progreso mostrado, lectura de texto, ajuste de ancho, cambio y conservación del apunte. No prueba un PDF real.

## Límites
PDF.js no está incluido en la base: `npm run lector:instalar` lo instala opcionalmente. Sin él, visor PDF nativo; las miniaturas de PDF, búsqueda, navegación avanzada y anotación sobre PDF no se verificaron en esta sesión. No se verificó reproducción de audio real, Safari, iPad, IndexedDB real ni impresión física. Pestañas generales de documentos, dos editores completos simultáneos, OCR, mejoras de agenda y las herramientas creativas pendientes requieren desarrollo posterior. No se modifica el original de los archivos. Las miniaturas automáticas se generan para hasta 30 tarjetas por tanda y se conservan en caché de memoria acotada. Respaldar antes de actualizar.
