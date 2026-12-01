# Kundari v0.28.33 — Academic Master Studio
Base acumulativa: v0.28.30. Acceso: Apunte → Editor avanzado → Académico.
- Mapa conceptual libre: nodos con texto y color, arrastre, conexiones dinámicas, añadir/eliminar nodos y conexiones.
- Tabla inteligente (bloque nuevo, no reemplaza tablas existentes): hasta 30 filas y 12 columnas; fórmulas con referencias A1, rangos, SUM, AVERAGE/PROMEDIO, MIN, MAX, COUNT, SQRT, ABS, + − * / ^ y paréntesis. Errores de referencia, división por cero y ciclos. Punto decimal en expresiones. No incluye hojas Excel completas, referencias entre tablas ni actualización de referencias al insertar filas intermedias.
- Calculadora académica genérica con variables y unidades editables. No es una herramienta clínica validada.
- Repaso en la hoja con preguntas y respuestas editables, revelado individual.
- HTML y vista previa usan representación estática de los bloques; respuestas en desplegables. No se garantiza paridad en DOCX ni en impresión/PDF.

## Verificación realizada
`npm test`: 294/294; `npm run check`: correcto. Chromium (storage simulado mediante import map): arrastre de nodo, agregar y conectar nodo, recálculo de tabla, añadir fila, cambio de variable, revelado de respuesta, reapertura de apunte, exportación HTML sin controles de edición. Sin errores de página en esta prueba. Capturas de la interfaz real en Chromium.

## Límites
Mapas con conexiones rectas y nombres de vista limitados (nombre completo disponible en controles); sin conectores curvos, selección múltiple ni diagramas de química especializados. Tablas inteligentes son independientes de tablas de texto. Falta formato condicional, funciones avanzadas, editor químico/ECG especializado, atlas, sincronización automática con flashcards, Safari/IndexedDB real, validación táctil física y exportación Word/PDF completa. No se modifican Kairumi ni mascotas.
