# Kundari v0.35.8 · Inicio y notificaciones
Base acumulativa: v0.35.7. No se altera el almacenamiento ni la identidad visual de las carpetas. Se conservan Inicio, su posición/configuración, Mi biblioteca unificada, temas y demás módulos.

- Inicio: compositor de Kairumi conectado al chat existente, búsqueda separada, accesos rápidos definidos, recientes, estado vacío de biblioteca compacto.
- Mi día: panel compacto con métricas y actividades reales, acceso a agenda, rutina y creación de pendientes.
- Tu progreso: anillo de rutina, métricas y actividad semanal reales; estado sin datos, no se simula progreso.
- Notificaciones: encabezado con iconos SVG, configuración única, cierre independiente, filtros agrupados, fila propia para marcar leídas y tarjetas con acciones separadas. Se mantienen los filtros y acciones previos.
- Contraseña: ojo SVG de trazo sin emoji, dentro del campo, alternancia con ojo tachado, etiqueta accesible y foco de teclado.
- Actualización de caché a 0.35.8.

Pruebas: `npm run check` y `npm test`. La validación visual real en Chromium no pudo completarse por bloqueo administrativo de navegación en el entorno. No se incluyen capturas simuladas. Cerbero conserva los recursos de la v0.35.7; el rediseño artístico y rig 3D quedan pendientes. No hay verificación en Safari/iPad real.

Ejecutar desde la carpeta: `npm i` y `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`. Dirección: http://127.0.0.1:4173/.
