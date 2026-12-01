# Kundari 0.28.27 — Professional Editor Studio

Base acumulativa: Kundari 0.28.24. El servidor, puerto, esquema de apuntes y mascotas se conservan. Respaldar apuntes antes de sustituir la carpeta. Iniciar con `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`.

## Etapas
- 0.28.25: página de composición libre vertical (900 × 1273 unidades), panel de capas, selección múltiple, agrupación, ocultar y bloquear, orden Z, posiciones y tamaños numéricos, alineación y distribución, ajuste a cuadrícula de 10 unidades. El lienzo horizontal anterior permanece compatible.
- 0.28.26: inspector contextual en el lienzo con fuente, tamaño, cursiva, negrita, alineación, espaciado, contorno, sombra, degradado, rotación, opacidad, formas e imagen con máscara/ajuste al marco. Decoración básica con formas y una nota adhesiva como figura. Panel lateral en pantallas amplias, desplegable en pantallas menores.
- 0.28.27: gráficas editables de líneas, circular y puntos por categoría, cronología editable; resumen estático de columna (suma, promedio, mínimo, máximo y cantidad); conserva barras, ecuaciones y diagramas anteriores.

## Verificación
- `npm run check`: aprobado.
- `npm test`: 285/285 aprobadas, 5 nuevas.
- Chromium con módulos reales y almacenamiento simulado: inserción desde Editor avanzado, posición Y=950, selección múltiple, alineación, agrupación, ocultación, bloqueo, edición de texto/cursiva, cambio de gráfica de líneas a circular con datos nuevos, persistencia exacta al reabrir apunte y exportación HTML sin controles de edición. Sin errores JavaScript en el recorrido.

## Límites
La página libre es un bloque vertical independiente dentro del apunte: no permite arrastrar arbitrariamente una tabla HTML u otros bloques del documento continuo al lienzo. Las capas son de objetos del lienzo; la tinta sigue en una capa separada. Las guías son cuadrícula e imán, no reglas físicas ni guías magnéticas entre objetos. Los cálculos de tabla son estáticos, no fórmulas recalculadas; su modelo se probó, no todo el recorrido de UI. Los puntos se representan por categorías, no son dispersión XY. Los diagramas de nodos con conectores dinámicos, texto curvo, fuentes importadas en el lienzo, química, sincronización de audio y reconocimiento manuscrito siguen pendientes. Exportación HTML verificada, PDF/Word/Safari/IndexedDB real y dispositivos físicos pendientes. Las nuevas herramientas no cambian por sí mismas las plantillas ya existentes. Kairumi no se modificó en esta etapa.
