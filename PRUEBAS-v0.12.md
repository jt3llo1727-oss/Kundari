# Pruebas v0.12
- Sintaxis: npm run check, aprobada.
- Node: 167/167, incluyendo validación de solicitudes y JSON, destino fijo loopback, motor desactivado por defecto, origen/host y manejo de errores. El contrato de Ollama se probó con una respuesta HTTP simulada, no con un modelo real.
- Chromium aislado: selección de una nota, edición del texto enviado, generación simulada, confirmación antes de guardar, tarjetas, preguntas, nota nueva y tratamiento de HTML no confiable como texto. Almacenamiento y API simulados.
- Regresión aislada: papelera y respaldo, centro de estudio, escritura manual. Aprobadas.
- Pendiente: Ollama real, calidad del modelo, Mac/Safari, IndexedDB/service worker en flujo integral, tiempos de inferencia y límites reales de contexto. No es una validación comercial.
