# Kundari 0.99.32 · Editor editorial

Versión acumulativa sobre el ZIP 0.99.31 optimizado, que a su vez nació de 0.99.30. No recupera los paquetes 1–9 de 0.99.63.

## Editor
- Seis pestañas de edición en una franja segmentada (Inicio, Insertar, Diseño, Dibujar, Estudiar, Vista). Mi apunte y Compartir permanecen en la cabecera como acciones de documento.
- Barra compacta de Inicio con fuente, tamaño, estilos, formato, color, párrafo, listas y favoritos; desplazamiento horizontal cuando no cabe. Las operaciones existentes de búsqueda, herramientas avanzadas y personalización siguen disponibles.
- Acceso Texto (vuelve al área editable), Mano (abre el estudio de dibujo existente), Seleccionar (selecciona el párrafo actual o conserva una selección existente). Mano no es un nuevo motor de tinta sobre la hoja ni Seleccionar un lazo gráfico.
- Panel de propiedades por secciones plegables: Texto, Párrafo, Página, Diseño, Fondo y Herramientas. Acciones reales, sin contenido de demostración.
- Se conserva el fondo del apunte y se usa el tema de la app, con controles táctiles adaptados y reducción de movimiento.
- No se cambia el modelo de datos ni las operaciones de sincronización. Los archivos de assets son idénticos a los del ZIP optimizado.

## Optimización acumulada
- Se conserva la carga bajo demanda de los recursos gráficos de mascotas; no se modifica su calidad.
- Se entrega el proyecto completo, sin dependencias instaladas, repositorio Git ni datos privados. Los archivos existentes del ZIP base se conservan.

## Verificación
- `npm run check`: correcto.
- `npm test`: 847 pruebas, 846 aprobadas, ninguna fallida, una omitida. Cinco pruebas nuevas estáticas de integración y caché. Tres expectativas de caché de una versión antigua se actualizaron.
- Se incluye `tests/editor9932_browser.py` para probar el editor real en tres dimensiones, con Chromium local y Playwright. No pudo ejecutarse en este entorno porque no dispone de un ejecutable Chromium utilizable y el navegador remoto no logró acceder al servidor local. Por ello no se declara validada la apariencia en iPhone, iPad ni escritorio.
- No se ha publicado en GitHub ni Render ni realizado pruebas contra datos de una cuenta real.

## Instalación
Se recomienda guardar un respaldo de los apuntes desde la aplicación y una copia del código antes de actualizar.
El ZIP contiene los archivos del proyecto directamente en su raíz. Puede extraerse sobre un checkout limpio del proyecto (0.99.30 o el ZIP optimizado 0.99.31); no borrar los directorios de datos ni limpiar el almacenamiento del navegador.
Ejecutar `npm install`, `npm run check`, `npm test` y `npm start` (puerto 4173).
