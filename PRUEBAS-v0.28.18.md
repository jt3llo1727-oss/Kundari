# Kundari v0.28.18 — Library, Learning & Planner Studio
Base acumulativa: v0.28.17.

- Biblioteca: resumen, filtros, vistas, acceso a plantillas y favoritos; conserva el lector anterior.
- Editor: insertar archivos como tarjetas vinculadas al original local, reutilizar archivos de Biblioteca, importar como apunte hijo, convertir TXT y encabezados Markdown básicos a texto editable. Imágenes compatibles pequeñas se integran visualmente. Archivos hasta 50 MB; conversión de texto hasta 1 MB.
- Comunidad: 30 plantillas originales gratuitas con ejemplos, estilos, tablas/listas/bloques según diseño, guía de edición y miniaturas del contenido. Se conservan los IDs anteriores.
- Estudio: nueve accesos funcionales a las herramientas existentes, métricas de sesiones locales, tarjetas pendientes y resultados, giro de flashcards por clic o teclado.
- Agenda: día, semana, mes y lista; eventos vinculables a apuntes, fecha y horario opcional de inicio/fin; conserva horarios, semestres, calificaciones y actividades anteriores.
- Novedades: guías de importación y agenda con capturas reales.

## Verificación
`npm run check` y `npm test`: 272 pruebas existentes aprobadas. Prueba de interfaz Chromium con módulos reales y almacenamiento simulado: alta local, temas, creación de cuaderno, inserción de TXT como bloque, conservación de la referencia al renderizar, importación de Markdown como apunte editable, Biblioteca con dos archivos, 30 miniaturas oficiales y plantilla con estilos guardados, creación y giro de flashcard, agenda semanal/mensual/diaria y evento vinculado a un apunte. Sin errores de página en ese recorrido.

## Límites
No se ha validado Safari ni IndexedDB real en esta entrega. Las capturas utilizan datos de prueba. PDF se abre en el lector existente; Office y otros formatos sin visor se conservan como archivos descargables. No hay conversión avanzada de PDF/Office a texto editable, anotación de PDF directamente en la hoja, reproducción multimedia inline, movimiento libre de cualquier bloque adjunto ni análisis de archivos con Kiremi nuevo. Las 30 plantillas tienen diseños y contenido enriquecido, no incluyen aún cuadernos completos ni demuestran absolutamente todas las herramientas. Agenda no añade sincronización externa, arrastre de eventos ni recurrencia general nueva; conserva clases recurrentes previas. El modo oral y nuevas funciones generativas no se añaden en esta entrega. Focus Rewards sigue sin cobros reales ni bloqueo nativo. No se modificaron las mascotas.

## Ejecutar
Respalda los datos desde la versión anterior. Detén el servidor antiguo, descomprime este proyecto y ejecuta `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`. Usa el mismo origen http://127.0.0.1:4173/.
