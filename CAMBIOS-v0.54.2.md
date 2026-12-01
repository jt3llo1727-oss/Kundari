# Kundari 0.54.2 — Navegación, iconos y estudio de Kiremi
Base acumulativa: 0.54.1. Conserva el almacenamiento existente y el puerto 4173. Haz una copia de seguridad antes de actualizar.

- Navegación: ruta sin recuadros ni subrayado, espacios horizontales consistentes y retirada del control redundante de barra lateral con el dock horizontal visible. El editor utiliza la flecha de regreso contextual; se retira el botón Salir.
- Información del documento: botón de 28 px anclado a una esquina de la ventana y panel de 235 px de ancho. Cambia de lado según la navegación; conserva zoom, páginas, palabras y guardado. Se comprueba la posición del dock y lanzador para evitar interferencias.
- Perfil: edición personal y académica agrupada, campos compactos, dos columnas adaptables a una en móvil. Conserva los mismos datos.
- Icono de aplicación: seis nuevos SVG planos (medio sol, sol completo, Cerbero, laureles, flor, llama), con fondo y símbolo de color libre. Recursos PNG originales de instalación regenerados para el medio sol; no modifica el logotipo de la marca. Los colores personalizados se aplican al icono de la pestaña y la vista previa; la instalación web y el sistema operativo pueden conservar el icono predeterminado.
- Kiremi: vista protagonista de la mascota, sección Vestidor separada del ambiente, selector de tonos y accesorios-emblema disponibles. No se sustituyen modelos ni atlas actuales. Descansos autónomos de 3–10 minutos, menor frecuencia de acrobacias y actividades en el hábitat menos rápidas. Los tiempos varían y se conservan las opciones de interacción, energía y movimiento reducido.
- Plantillas: mejora editorial de encabezados, subtítulos, tablas y márgenes de los 30 diseños existentes, conservando contenido, identificadores y bloques editables. No se cambia la galería de Comunidad.

Pendientes: ropa real adaptada a cada especie y a cada fotograma de animación; el vestidor actual usa emblemas 2D, no prendas 3D. La interfaz es una aproximación a la referencia conceptual, no una reproducción literal. Falta la renovación visual profunda e individual de las 30 plantillas. No se ha verificado el icono dinámico en iOS/PWA instalada, los ciclos largos completos de las mascotas, ni dispositivos físicos. No se publica el sitio remoto.

Validación: npm run check; npm test; recorrido aislado de interfaz en Chromium con datos de demostración.
