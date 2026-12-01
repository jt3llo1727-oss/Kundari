# Kundari 0.53.6 — Biblioteca y Kiremi
Base acumulativa: 0.53.5; mismo puerto 4173 y almacenamiento. Realiza un respaldo antes de actualizar.

- Biblioteca: presentaciones diferenciadas de portadas, galería, mosaico, carpetas con pestaña, lista y tabla; se conserva el contenido, icono y color de cada colección. Apuntes nuevos sin preferencia previa se muestran en lista; preferencias explícitas de cada carpeta se conservan.
- Encabezado: margen vertical fijo para evitar desplazamientos según la altura del contenido.
- Exámenes: configuración y sesión de examen a ancho disponible. Laboratorio: nombres más claros y pasos de uso por herramienta. Se mantienen los motores de estudio.
- Kundari Voice: cabecera con tinta contrastada, pestañas distribuidas, cuenta y actualización separadas.
- Comunidad: miniaturas de recursos propios/importados con contenido real simplificado. Renovación profunda de plantillas pendiente.
- Kiremi: se elimina el selector de versiones antiguas y controles experimentales de mascota; se mantienen recursos históricos internos. El camaleón recupera el atlas de marcha clásico en movimiento y conserva el retrato/gestos actuales; se desactiva el efecto de brillo al pasar el cursor. Zonas de movimiento inferior, superior, lateral izquierdo, lateral derecho y libre. Configuraciones previas explícitas se conservan cuando corresponden; estilo visual unificado. Los ambientes se editan en Mi mundo. Se simplifica el texto de Mi pequeño mundo y los widgets colocan la vista previa arriba y controles debajo.
- Conversación: Enter no cambia. No se rediseñan las secciones aprobadas ni se amplía la IA.

Verificación: npm run check y npm test (591 de 591). Prueba de interfaz aislada en Chromium escritorio 1440×1050, almacenamiento simulado: cinco vistas, lista por defecto, siete encabezados a 20 px, examen, contraste de Voice, selector de zona y widgets. Se actualizaron pruebas que esperaban controles antiguos o el número de caché anterior. No se ha comprobado visualmente la marcha en dispositivos físicos ni se ha confirmado el origen de las rayas reportadas; quedan pendientes revisión de animaciones, renovación profunda de Mi mundo, plantillas y pruebas Safari/móviles. Autenticación real Apple/Google y publicación Work pendientes.
