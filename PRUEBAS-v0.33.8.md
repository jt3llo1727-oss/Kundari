# Kundari v0.33.8 · Creative Experience
Actualización acumulativa a partir del ZIP completo Kundari-v0.33.7. Mismo origen local, puerto 4173, modelo de almacenamiento y módulos previos. No se modifica Kairumi ni Kiremi.

## Cambios
- Fondo único del editor: una capa que cubre el área de trabajo, independiente del zoom y del papel. Se quitan contenedores exteriores y el fondo opaco del envoltorio vertical. El fondo opcional sigue disponible en el centro de impresión (impresión y PDF del navegador), sin modificar el original. Se corrige el texto explicativo del selector de fondo.
- Galería de ocho bloques destacados y citas (información, recuerda, importante, conclusión, memoriza, cita, nota clínica y sin icono). Título e icono editables, borde/línea izquierda/derecha/sin borde, grosor, radio, color de texto, fondo y acento independientes, opacidad del fondo y vista previa. Se puede convertir el párrafo actual conservando el formato y editar un bloque nuevo ya insertado. Los bloques antiguos siguen disponibles.
- Resaltador personalizado en barra compacta y selección flotante: selección de texto, cualquier color (rueda, HEX, RGB, HSL y cuentagotas donde esté disponible mediante el selector existente), opacidad, colores recientes, colores guardados de la paleta, quitar resaltado. El resaltador nuevo opera sobre una selección no vacía; el resaltador anterior sigue en la barra completa.
- Barra flotante existente ampliada con negrita, cursiva, subrayado, resaltador y bloques destacados, manteniendo las acciones de Kairumi.
- Galería de seis estilos de tabla, vista previa de filas/columnas y encabezado opcional. Celdas editables, se conservan acciones anteriores de tablas. No sustituye el modelo de tablas ni añade arrastre de columnas.

## Verificación
- npm run check: aprobado.
- npm test: 401/401, con tres pruebas nuevas y actualización del prefijo de caché esperado.
- tests/creative338_browser.py: Chromium aislado, almacenamiento simulado. Verifica capa única, selección y resaltado rgba conservando negrita, conversión y edición de bloque con línea, inserción de tabla, conservación de estilos en vista previa con fondo. No equivale a una prueba del almacenamiento real o PDF físico.

## Límites
No se finalizan los nuevos editores de imágenes, formas y tipografías, biblioteca de acabados, favoritos de recuadros, capas ni lienzo libre independiente. La barra contextual de texto amplía el menú existente; no modifica el motor de IA. El fondo en impresión ocupa el margen de la página física; los bordes sin impresión dependen del navegador y de la impresora. Se mantiene la limitación de bloques demasiado altos del centro de impresión. Pendientes de comprobación Safari, iPad/iPhone, impresora física, exportación PDF efectiva y almacenamiento real. No se promete fidelidad Word de todos los estilos.

## Actualizar
Respaldar notas y conversaciones; no borrar datos del sitio. Detener el servidor anterior (Ctrl+C), abrir la carpeta de esta versión, ejecutar `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start` con los modelos instalados, o `npm start` sin IA. Mantener el mismo perfil de navegador y entrar en http://127.0.0.1:4173/?utm_source=chatgpt.com#k287-about. El fragmento identifica el apartado Acerca de; la aplicación vive en el mismo origen. Cerrar las pestañas antiguas y recargar para que el service worker nuevo se active. Conservar la carpeta privada de datos del servidor si se utilizan cuentas piloto.
