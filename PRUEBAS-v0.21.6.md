# Kundari v0.21.6 · Pruebas y límites

- `npm run check`: aprobado.
- `npm test`: 221/221, incluidos 5 nuevos casos de esquema portable, aritmética segura, escape de HTML, contrato de intención y detección de selección modificada.
- `python tests/everywhere216_isolated.py`: aprobado en Chromium. Entorno con almacenamiento simulado y respuestas simuladas de Ollama. Comprueba cuaderno único, cuatro recientes, portadas, chat lateral y completo compartido, selección autorizada, requisitos, reemplazo confirmado con conservación de párrafo vecino y versión, calculadora y conservación al cambiar vista, ocultación de controles en impresión.
- Exportación HTML autónoma: ejecutada en Chromium sin servidor; cálculo 50 → 150 al modificar una variable.
- Validación pendiente: Safari/macOS, IndexedDB y service worker reales, motor Ollama real, impresión/archivos exportados en aplicaciones de terceros, todas las interacciones y regresión manual completa. El estado del motor indica configuración, no conexión verificada. No se ha validado exactitud factual del modelo.

El ZIP no incluye datos de usuario ni modelos Ollama. Mantén el origen http://127.0.0.1:4173/ y el perfil de navegador. Exporta respaldo general y memoria de Kairumi por separado antes de cambiar de versión.
