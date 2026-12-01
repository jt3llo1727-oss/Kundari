# Kundari v0.29 — Kairumi & Kiremi

Base acumulativa: Kundari v0.28.57. No se cambian diseños de cuadernos, carpetas, editor, mascotas ni configuración del origen local.

- Chat: formato seguro de títulos, listas, negritas, código y tablas Markdown sencillas; el HTML de las respuestas se escapa. Copiar/descargar conserva texto original. No es un motor Markdown completo.
- Opciones de mensaje (+): instrucciones por conversación, hasta 20 líneas de 350 caracteres. Se guardan en el historial local y se envían con los siguientes turnos, junto con las instrucciones del apunte autorizado si corresponden. La verificación literal existente detecta frases ausentes; la revisión por modelo no garantiza fidelidad factual. El contexto del apunte se autoriza por envío, no se accede automáticamente a otros documentos.
- Opciones de conversación: Comprobar motor consulta los modelos de Ollama vía loopback. Distingue servicio alcanzable y modelo instalado; no asegura que genere respuestas.
- Estudiar: convierte una respuesta en hasta 20 flashcards o preguntas mediante el adaptador existente; valida JSON, rechaza salida truncada y exige seleccionar y guardar explícitamente. Se registra en Estudio sin vincular a una fuente original; las tarjetas derivan de texto de IA, no de evidencia validada. No disponible en chat temporal. No guarda automáticamente.
- Contrato de contexto admite Kundari, Kaedari, Kynari y Kiyari. No conecta las apps, no sincroniza memoria ni importa un motor independiente. El modelo sigue siendo Ollama externo. No se incluye ningún modelo en el ZIP.

## Verificación
- `npm run check`: aprobado.
- `npm test`: 333/333; se actualizaron seis regex de pruebas antiguas únicamente para la nueva versión del caché, conservando sus comprobaciones de recursos. Cinco nuevas pruebas (formato y escape, validación de resultados, migración, contextos por aplicación, health con adaptador simulado).
- `python tests/kairumi29_browser.py`: Chromium aislado, UI real, proveedor y almacenamiento simulados. Se comprobaron dos turnos con la misma instrucción, tabla renderizada, diagnóstico simulado y guardado selectivo de una tarjeta. No se probó generación real, calidad semántica, Safari, IndexedDB real, PDF.js o modelo de visión.
- Conserva claves de almacenamiento anteriores. Exportar respaldo general y exportar conversaciones/memoria JSON por separado antes de actualizar. No es un servicio comercial ni clínico validado.

Inicio: `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`. Requiere Ollama ejecutándose y los modelos descargados localmente. URL http://127.0.0.1:4173/.
