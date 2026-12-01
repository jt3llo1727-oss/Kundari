# Kundari v0.32.6 · Spaces Studio
Base acumulativa: Kundari-v0.32.5.zip. Sin migración destructiva; los identificadores y contenido de carpetas, apuntes, archivos y audio conservan su formato. Los campos nuevos son opcionales. Los contenedores antiguos de raíz se interpretan como espacios; los anidados sin tipo explícito, como temas. Los apuntes con portada, título de cuaderno o páginas hijas conservan su condición de cuaderno; otros aparecen como apuntes independientes.

## Implementación
- Mis espacios, nombre configurable en su encabezado y Ajustes. Entrada directa al contenido mixto con filtros, mosaico, cuadrícula y lista por contenedor. Cuadernos conservan portada y permiten cambiar la vista de sus páginas.
- Nuevo menú para añadir carpetas, temas, espacios anidados, cuadernos, apuntes, archivos, grabaciones importadas, tarjetas de estudio. La opción Plantilla lleva al catálogo; no asigna automáticamente el destino. Los enlaces a archivos existentes son referencias, no copias.
- Menú contextual por clic derecho y botón visible de opciones; tamaño, orden (flechas y arrastre en computadora), selección y movimiento múltiple. El movimiento de un cuaderno conserva las páginas. El movimiento de archivos cambia el vínculo del espacio; no duplica el archivo ni borra su contenido original.
- Ruta navegable, retorno al espacio desde editor, resaltado de pestaña activa y enlace al contenedor en barra lateral.
- Creador de cinco pestañas: General, Diseño, Icono, Tipografía, Avanzado. Sin variaciones rápidas ni selectores duplicados; vista previa, mosaico con otros contenedores existentes y estilos guardados. Los estilos guardan parámetros, no imágenes o logos adjuntos.
- Acabados compartidos entre vista previa y tarjetas reales; marmoleado vectorial local, lino, intensidad de textura, fondo de imagen con ajuste cubrir/contener, posición, opacidad y sombra. Franja opcional, márgenes, radio, borde, tamaño de icono y título, alineación y contraste de fondo sólido.

## Pruebas ejecutadas
- npm run check: aprobado.
- npm test: 377/377 (373 anteriores + 4 nuevas). Ver tests/spaces326.test.mjs.
- python tests/spaces326_browser.py: aprobado en Chromium aislado, almacenamiento simulado y SVG locales incorporados a las hojas de estilo de prueba. Verifica creación y clasificación de carpetas y apuntes, textura seleccionada, pestaña avanzada, guardado de estilo, filtros, vistas, vuelta desde el editor, movimiento de apunte y vínculo de PDF, nombre configurable y vistas de páginas de cuaderno. No utiliza documentos personales reales.

## Límites
- Safari, iPad, iPhone, almacenamiento IndexedDB real y actualización de caché en una instalación existente requieren pruebas. El arrastre y las vistas móviles necesitan revisión física; en pantalla táctil se conservan los botones de orden y menú.
- Recorte avanzado de imagen con edición gráfica, posición individual del icono, nuevos favoritos/fijado para todos los tipos, renombrado universal, compartir/exportar/duplicar/eliminar masivamente, deshacer movimientos y papelera universal no están completados. Las tarjetas del menú son tarjetas de estudio, no un nuevo tipo visual libre. El acceso a plantillas no garantiza la carpeta de destino. Se mantienen las funciones existentes de grabación desde Audio y enlaces dentro de apuntes.
- No se cambian los módulos de IA, mascotas, editor avanzado, planes ni pagos. Los pendientes anteriores de paginación, lienzo independiente y estabilidad siguen abiertos.
- Respalda los datos existentes antes de actualizar. Usa el mismo origen http://127.0.0.1:4173/. Cierra pestañas antiguas para aplicar la actualización de caché.
