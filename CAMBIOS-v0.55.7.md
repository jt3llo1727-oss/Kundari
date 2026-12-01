# Kundari 0.55.7 · Paquete 14

- Se elimina el pie técnico permanente de Ollama/Internet y se conserva solo la advertencia discreta de exactitud. Configuración técnica en Diagnóstico.
- Estado del motor actualizado al abrir el chat y cada 30 s cuando está inactivo; la respuesta satisfactoria también confirma disponibilidad. El estado no equivale a una prueba de todos los proveedores.
- Flujo NDJSON real desde el adaptador de Ollama al chat, con texto progresivo y detención mediante AbortController y cierre de conexión. El modo de revisión de fidelidad conserva la respuesta no progresiva; cancelar allí no garantiza detener la inferencia del servidor. Las respuestas interrumpidas no se guardan como completas; se recupera el borrador.
- Mantiene el modelo cargado 10 minutos cuando el proveedor lo permite. Modo rápido limita historial reciente a 10 000 caracteres (mantiene el último mensaje y el contexto autorizado independiente). Sin prometer una mejora cuantificada de velocidad.
- Prueba explícita de investigación en Diagnóstico: una consulta fija a Brave Search, sin enviar apuntes ni recuerdos. Requiere KAIRUMI_BRAVE_KEY en el entorno del servidor; no se incluye una clave. No se afirma lectura completa de páginas.
- Adjuntos de texto y documentos: extracción local hasta 300 000 caracteres (PDF hasta 100 páginas, archivo hasta 8 MB), selección de fragmentos de hasta 8 000 caracteres con vista previa. No es análisis integral de documentos largos, OCR o comprensión de diseño. PDF requiere lector opcional (`npm run lector:instalar`).
- Conserva el acceso Mac e iPhone por Wi-Fi; las API privadas siguen deshabilitadas en móvil. Iniciar con `npm run start:ia:cel` para activar el motor de Mac.
- Validación: 653 pruebas Node, sintaxis y prueba aislada de interfaz Chromium con proveedor simulado. No se verificaron Ollama ni Brave reales en este entorno, ni PDF real con lector opcional instalado. No incluye pagos, infraestructura de producción o sincronización.
