# Kundari v0.28.51 — Interactive Learning Studio
Base: ZIP v0.28.46. Se conservan archivos anteriores y modalidades de hoja.

## Implementación
- Estudio → Investigación: importa una copia de las citas guardadas en Biblioteca, conserva ID de archivo y página; permite fragmentos manuales, proyecto, etiquetas, estado y comentario personal; filtros de texto, proyecto y estado.
- Cada fragmento permite preparar una tarjeta, una tarjeta de texto con una frase oculta, o una pregunta abierta. La respuesta se toma del fragmento editable; el usuario redacta la pregunta o elige la frase literal. No se genera contenido mediante IA.
- Flashcards: colas programadas, nuevas y falladas pendientes; búsqueda en el listado. Se conserva el algoritmo de repetición espaciada de study-model.js y las cuatro valoraciones existentes.
- Progreso: previsión de carga según fechas de repaso de los siguientes siete días (hoy incluye atrasadas).
- Se mantienen el banco de preguntas, exámenes y bloques de repaso anteriores. No se alteraron los editores de hoja ni Kairumi/Kiremi.

## Pruebas
`npm run check`; `npm test` (323 pruebas). `python tests/research51_browser.py` utiliza Chromium con módulos cargados mediante import map y almacenamiento simulado: importación TXT, cita, proyecto y etiquetas, tarjeta con archivo vinculado, valoración, pregunta abierta y reapertura. Capturas reales de ese flujo.

## Limitaciones
No incluye OCR, PDF.js sigue siendo opcional y no validado aquí con PDF real. No incluye generación automática de preguntas, extracción automática de archivos completos, grafo de investigación, etiquetas masivas ni sincronización entre dispositivos. La pregunta y la respuesta modelo son editables; las citas copiadas pueden modificarse independientemente del original. No se probó Safari ni IndexedDB real. No se realizaron nuevas mejoras de paginación ni del lienzo libre.
