# Kundari 0.54.7 · Kairumi · Paquete 04: Creación de contenido

Base acumulativa 0.54.6; mismo puerto 4173. No se modifica el diseño del editor ni se activan cobros.

- Creador de materiales en el chat único: 17 formatos (11 de texto y 6 bloques interactivos), tema, fuente autorizada y preferencias. Prepara una solicitud editable, no realiza envíos automáticos. Revisión del contexto antes de enviar.
- El modo de fuente exclusiva comienza una conversación nueva, previa confirmación; no reutiliza historial, recuerdos, adjuntos ni búsqueda web. La fidelidad depende del modelo y requiere revisión. La conversación anterior normal se conserva.
- Vista de bloques validados con el esquema existente de tablas, gráficas, calculadoras, tarjetas, preguntas y listas. Inserción mediante la acción existente Insertar bloque, con confirmación y apunte abierto. Validación de estructura no equivale a verificación factual.
- Exportar respuesta como HTML autónomo, con encabezados, listas y tablas reales y texto escapado; no ejecuta código generado. Para crear/anexar apuntes se conserva la vista previa y confirmación, con comprobación de que el documento de destino no haya cambiado. Las exportaciones PDF y DOCX se conservan desde el editor; no se añade exportación de archivos nativos nuevos desde chat.
- Generación real depende de Ollama instalado y configurado. No se añade generación de imágenes ni diagramas visuales; los esquemas son textuales. Las fórmulas en texto y los bloques de calculadora existentes no sustituyen un sistema de composición matemática nuevo.

## Verificación
611 pruebas automáticas pasan (4 nuevas; 3 expectativas de versión de caché actualizadas). Comprobación sintáctica. Chromium aislado: selección del formato y fuente, revisión previa, solicitud sin memoria ni historial anterior, renderizado de tabla, vista previa y confirmación de guardado mediante callback simulado. No se probó la generación con Ollama real, la escritura en disco desde ese recorrido aislado ni dispositivos físicos. La personalización, ayuda, perfil de fundadora y pagos desactivados se mantienen.
