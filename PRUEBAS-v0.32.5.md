# Kundari v0.32.5 — Editor & Design Refinement
Base acumulativa: v0.32. Sin eliminar archivos ni sustituir el diseño aprobado.

## Cambios
- Distribución automática opcional en páginas verticales (Organizar herramientas). Mueve bloques completos al escribir, tras una breve pausa. Conserva el orden, los nodos y el cursor de texto; no divide párrafos largos, no compacta hojas al borrar y no reemplaza una paginación profesional. No modifica las otras modalidades. Desactivada de forma predeterminada.
- Fondo del apunte: ocho favoritos locales reutilizables, con nombre, y aplicación confirmada a los apuntes del mismo cuaderno. No aplica a otros cuadernos; los nuevos apuntes no heredan automáticamente el fondo. Se conservan los ajustes e imágenes compatibles. No cambia la exportación de fondos.
- Visor de las 30 plantillas: sección «Explora cómo está hecha», basada en las herramientas declaradas del recurso; instrucciones generales, no un tutorial interactivo ni inspección automática de objetos. Se mantienen las plantillas originales y su editabilidad. No se afirma un nuevo rediseño individual de las treinta.
- Caché y versión actualizadas.

## Validación
- npm run check: correcto.
- npm test: 370/370.
- tests/refine325_browser.py: Chromium aislado con almacenamiento simulado. 40 bloques preservados y cursor mantenido, reapertura, favoritos de fondo, guía de plantilla y modo completo.
- tests/refine325_previews.py: 30 vistas completas, zoom, Escape, regreso del foco y vista móvil en Chromium aislado.

## Pendientes
Safari, iPad, Apple Pencil, IndexedDB real, exportación fiel, paginación automática con división de párrafos, lienzo libre independiente, rediseño visual profundo de las plantillas y validación de la aplicación de fondos a cuadernos con datos reales. Kairumi, Kiremi, mascotas, nube y pagos no cambian. Realizar respaldo antes de actualizar.

## Personalization Studio — correcciones solicitadas en la revisión de la v0.32
- Creador de materias y temas: selectores visuales de estilo, altura y familia de título; muestra persistente, menos texto y controles de fondo, icono y texto separados. Botón + para ampliar catálogo. Rueda cromática compartida existente (HEX/RGB/HSL, paletas guardadas). Los estilos de tarjetas previos se mantienen; no se reescribe Notebook Studio.
- 1,149 variantes vectoriales sólidas y regulares Font Awesome 5 Free, más los iconos lineales anteriores. Búsqueda por nombre y algunas equivalencias en español, categorías aproximadas, carga en lotes; importación de logo propio existente. No incluye favoritos/recientes de iconos, traducción completa del catálogo, ajuste independiente de grosor/posición, ni nuevas ilustraciones originales. Atribución: Font Awesome Free, copyright Fonticons, Inc.; iconos CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ y https://fontawesome.com/license/free. Adaptación: contornos vectoriales convertidos de la fuente local a SVG, sin redistribuir archivos de fuentes.
- Galería de tipografías con muestra de cada familia, alias y nombre técnico, búsqueda, favoritos, texto editable, tamaño, grosor y espaciado. Selección en vista previa antes de guardar; no se modifica el contenido de notas. Las fuentes no instaladas usan fallback; la familia visible depende del dispositivo.
- Contraste corregido en paneles y navegación de Ajustes; banner de Planes y pagos hereda acento y tinta de contraste. No certifica todos los componentes de la app; las personalizaciones de cada materia siguen siendo explícitas.
- Mis archivos: encabezado y ruta corregidos; referencias múltiples por ID desde archivos a materias/temas y notas/cuadernos, búsqueda por destino, importación desde materia, consulta lateral desde apunte. No se duplican blobs. Desvinculación por casillas. No incluye arrastrar y soltar ni limpieza automática de referencias a elementos borrados. Las fuentes con página siguen separadas.
- Prueba de navegador: tests/personalization325_browser.py (Chromium aislado, blobs y almacenamiento simulados), materia, iconos, rueda, tipografía, contraste, banner, vínculos. No acredita Safari/IndexedDB real. Mantener respaldos. No cambia IA, mascotas ni pagos reales.
