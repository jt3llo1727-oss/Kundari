# Kundari v0.28.45 — Smart Workspace Studio
Base acumulativa: v0.28.42. No cambios de diseño en las tarjetas de materias/carpetas, Notebook Studio ni Kairumi/Kiremi.

## Nuevas funciones
Editor avanzado → Organización inteligente: colección editable de hasta 100 registros con título, estado, prioridad, fecha, etiqueta y notas; vistas tabla, tarjetas y tablero; filtros por estado, búsqueda y orden por título, fecha o prioridad. Lista de progreso de hasta 100 tareas. Bloques de texto sincronizados localmente entre apuntes (edición al confirmar el campo); inserción de copias vinculadas mediante Reutilizar bloque. Bloque de documentos vinculados y diálogo de referencias entrantes/salientes. Exportación estática de estos bloques a HTML y DOCX; vista previa de impresión con contenido estático.

## Verificación
- npm run check: correcto.
- npm test: 313/313 (308 previas + 5 nuevas).
- Chromium aislado, almacenamiento simulado: filtro, cambio de vista y de estado, progreso, navegación a otro apunte, reutilización y edición de un bloque vinculado, referencias entrantes y reapertura, contenido de HTML y XML de DOCX. Sin errores de página en este recorrido.

## Límites
Los campos de colecciones son fijos; no hay propiedades personalizadas, relaciones entre colecciones, arrastre Kanban ni fórmulas de colección (las tablas inteligentes anteriores siguen disponibles). Sincronización de texto plano en el mismo espacio local, no colaboración, nube ni sincronización entre dispositivos. Restauraciones de historial, importaciones o copias independientes no se han validado para reconciliación de bloques vinculados. No se han validado Safari, IndexedDB real, Word de escritorio ni el comportamiento completo de cada modo de hoja; las nuevas herramientas son bloques integrados en el editor existente. No se implementa lienzo independiente de hoja completa. No se modificaron las plantillas oficiales. Exportaciones estáticas no conservan interactividad.
