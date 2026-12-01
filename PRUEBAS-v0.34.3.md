# Kundari v0.34.3 · Kairumi Intelligence

Actualización acumulativa sobre v0.34.0. Puerto 4173 y clave de historial `kundari.kairumi.personal.v1` sin cambio. No incluye datos personales.

- Chat único: ocho formatos de respuesta, instrucciones conservadas, vista previa opcional de fuente, contexto fijado, historial, instrucciones y recuerdos. Cancelar no envía ni guarda el mensaje. El formato seleccionado guía al modelo; no garantiza su cumplimiento.
- Memoria: se puede excluir uso y aprendizaje mientras se mantenga desactivada la casilla en la conversación. La configuración global y el chat temporal mantienen sus restricciones. No se introduce memoria compartida entre aplicaciones.
- Studio: copia manual de solicitudes y regreso manual de texto/Markdown (hasta 12 000 caracteres); preparar apunte editable, revisar y confirmar mediante el flujo existente. No se genera PDF ni imagen en este módulo ni se transfieren archivos automáticamente.
- Ejecutar `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`.
- Verificado: `npm test` 416/416; `npm run check`; pruebas aisladas Chromium `tests/kairumi-connect340_browser.py` y `tests/intelligence343_browser.py` con almacenamiento, portapapeles y motor simulados. La nueva prueba comprueba cancelación, contexto, ausencia de recuerdos y aprendizaje con casilla desactivada, formato e importación editable hasta la vista previa.
- Pendiente: Ollama real, Core independiente, Safari/iPad, persistencia real, transferencia automática segura de archivos y memoria entre aplicaciones. Se necesita el código de Core para implementar y verificar el protocolo mutuo.
