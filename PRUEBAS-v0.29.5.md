# Kundari v0.29.5 — Intelligence Master Studio
Base acumulativa: v0.29. Se mantienen los archivos anteriores, mascotas, diseños, claves de almacenamiento y URL local.

- Contexto fijado explícito por conversación (3000 caracteres), adicional a las instrucciones. Se envía como material de contexto, no instrucción de sistema; no se guarda en chat temporal. Límite combinado 10 000 caracteres, se rechaza exceso. No es memoria semántica ni búsqueda automática de todo el historial. Los recuerdos aprobados anteriores se mantienen.
- Crear / anexar apunte desde una respuesta: editar Markdown sencillo, elegir título, carpeta y modalidad continua, vertical o horizontal; revisar vista previa antes de confirmar. Anexar preserva HTML previo y registra una versión anterior con configuración. Detecta cambios en contenido/título del destinatario desde la vista previa. No crea automáticamente lienzos ni aplica plantillas, no modifica ni elimina notas arbitrariamente. El HTML de la IA se escapa; se usa el sanitizador existente de Kundari al guardar. No se garantiza la veracidad del material generado. Respuestas marcadas truncadas o con restricción literal incumplida no se pueden usar en este flujo ni en el flujo de estudio desde chat.
- Se conserva material de estudio revisable y el flujo de edición de selección existente. El contexto fijado y las instrucciones se almacenan en el historial local (exportar por separado). No se incorpora un modelo al ZIP.
- KAIRUMI Core independiente no estaba disponible. Se conserva el adaptador y contrato incluido, no se afirma integración efectiva entre apps, ni ejecución autónoma mediante llamadas de herramientas.

## Pruebas
- npm run check: aprobado.
- npm test: 337/337 (4 nuevas pruebas: validación de plan/escape, detección de cambios, límites de contexto, migración de memoria).
- python tests/intelligence295_browser.py: Chromium con UI real, proveedor y almacenamiento simulados. Dos turnos con instrucciones y contexto persistente, tarjetas seleccionables, vista previa sin escribir, creación de apunte vertical y anexo a documento con historial intacto. No prueba la calidad de un modelo real, Safari, IndexedDB real, PDF.js ni dispositivos físicos. No se prueba específicamente el anexo desde el panel flotante al documento activo.
- Inicio: KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start (Ollama y modelos locales requeridos). http://127.0.0.1:4173/. Respaldar apuntes y exportar memoria/conversaciones por separado antes de reemplazar la carpeta.
