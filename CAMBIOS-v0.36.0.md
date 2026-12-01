# Kundari v0.36.0 · Widget Studio
Base acumulativa 0.35.9. Se conserva el mismo origen, IndexedDB, esquema `home359`, carpetas, biblioteca y navegación. No hace falta borrar datos.

- 16 temas, cinco colores y cuatro columnas de escritorio, con miniaturas más bajas y fichas de tamaño contenido; dos columnas en móvil.
- Galería unificada de 18 widgets, encabezados descriptivos, controles de tamaño, color, selección y orden. Las vistas previas usan dimensiones intrínsecas, no transformaciones de escala. Los datos reflejan el perfil, sin estadísticas inventadas.
- Calendario: se separa la clase de la tarjeta de la cuadrícula de siete columnas; pequeño muestra fecha y próximos eventos, mediano mes completo, grande mes y eventos. Pendientes: total del día, avance y lista interactiva. Concentración: temporizador circular con inicio/pausa. Tiempo de estudio: minutos reales de los últimos siete días. Horario: clases y horas. El resto de widgets conserva su contenido y controles con el nuevo sistema de presentación común.
- Inicio predeterminado conserva el buscador, Kairumi, Mi día, Tu progreso y acciones rápidas. Sin duplicación de biblioteca/apuntes recientes por defecto.

## Verificación
`npm run check` correcto; `npm test`: 470/470. Ocho aserciones de versiones anteriores actualizadas únicamente para comprobar el nuevo identificador de caché; mantienen comprobaciones de archivos e integración. Cuatro pruebas nuevas para calendario, registro semanal y catálogo.
Chromium aislado con almacenamiento simulado: cuatro columnas y 80 muestras, paneles iguales de 537.8 × 300 px, galería de 18, calendario en tres tamaños, siete columnas en mediano y sin escalado, añadir, reordenar, guardar y restablecer; sin errores JS en el recorrido. Las capturas muestran datos reales del perfil vacío de prueba. Safari, almacenamiento real y dispositivos físicos no verificados; tampoco todos los tamaños de todos los widgets individualmente.

## Widgets nativos (pendiente)
Se conserva un catálogo central de identificadores, tamaños y preferencias; `month360` y `studyWeek360` calculan datos sin depender del DOM, útiles para una futura capa nativa. El proyecto web no instala widgets en la pantalla del teléfono. WidgetKit y App Widgets requerirán proyectos nativos, un mecanismo seguro de compartir datos y pruebas en dispositivos. No se incluye esa integración en esta entrega. Cerbero se mantiene para su auditoría posterior.

## Ejecutar
`npm i`
`KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`
http://127.0.0.1:4173/
