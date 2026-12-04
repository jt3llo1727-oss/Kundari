# Kundari 0.99.30 — revisión acumulativa r2

Base: 0.99.29. Versión pública 0.99.30; identificador interno de recursos y caché 0.99.30-r2 para distinguir esta entrega de las anteriores.

## Editor y apariencia
- Seis pestañas (Inicio, Insertar, Diseño, Dibujar, Estudiar y Vista), controles de vista funcionales, cinta contraíble, grupos identificados, búsqueda de herramientas y paneles. Se conservan las herramientas existentes de formato, imágenes, tablas, elementos visuales, historial y pegado enriquecido. No se reemplazó el editor por un prototipo.
- Papel automático claro u oscuro cuando no está personalizado; elección explícita de color (también blanco), restauración automática y contraste del texto predeterminado. Los formatos explícitos se conservan. Las hojas blancas antiguas sin indicador explícito pueden requerir volver a elegir su fondo.
- Contraste de las pestañas y controles de interfaz oscura, distribución adaptable y acceso Compartir en la barra móvil. Compartir permite compartir texto o exportar; no crea enlaces remotos ni permisos.
- Búsqueda de páginas de cuadernos y conservación de las opciones de diseño existentes.

## Actividades
- Formularios agrupados, prioridades, filtros, días de rutina y recordatorios individuales configurables. Recordatorios locales mientras la aplicación está activa; no son push en segundo plano.

## Validación
- npm run check: correcto. npm test: 844 aprobadas, 0 fallidas (incluye tres pruebas nuevas de recordatorios).
- Prueba aislada de navegador Chromium: recorte 400 a 300 px y deshacer, posición de desplazamiento, paneles, separadores, menú, estudio de portadas, fondo automático y blanco explícito, restablecimiento, buscador, Vista, Compartir, contraste de pestaña oscura y visibilidad del botón en pantalla de 390 px. Servicios de cuenta y almacenamiento simulados en esta prueba; no valida sincronización real ni Safari nativo.

## Pendiente
- Enlaces privados, permisos y colaboración remota; notificaciones push con la aplicación cerrada; fidelidad completa de pegado de widgets externos y revisión exhaustiva de todas las operaciones de edición y formularios; pruebas en dispositivos reales y Render. No se declara ninguna de estas funciones como terminada.

## Instalación
Descomprimir en la raíz de Kundari sobre 0.99.29 o la entrega anterior 0.99.30. Ejecutar npm run check y npm test. Revisar antes de publicar. No se incluyen datos ni credenciales. La versión de caché cambia para que el navegador descargue los recursos revisados.
