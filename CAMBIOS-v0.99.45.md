# Kundari 0.99.45 — Refinamiento global del editor
Base: 0.99.44-r1. Actualización acumulativa sobre la versión instalada.

- Barra superior: las seis categorías se montan con clases propias, sin la cascada anterior. Ancho limitado, distribución uniforme, indicador inferior discreto, buscador único y panel lateral conservado.
- Inicio: fuente centrada, tamaño alineado, grupos visuales de alineación, listas, sangría e interlineado.
- Revisión: selector de idioma completo, interruptores con pista y círculo independientes, diccionario persistente con búsqueda y eliminación individual. Sugerencias locales de repetición, puntuación y espacios; aplicar/ignorar explícitamente. No es un corrector gramatical completo. La ortografía y autocorrección dependen del dispositivo; el diccionario nativo es independiente.
- Diseño: acceso a color de la hoja y seguir tema, fondo del espacio detrás de la hoja separado, composición con acciones sobre elementos, plantillas con fragmentos de contenido real y diseños propios separados. Las miniaturas no ejecutan elementos activos ni cargan multimedia.
- Herramientas: lienzo libre en Dibujar, estructuras avanzadas en Insertar, formato de párrafo y fuentes en Inicio, búsqueda/reemplazo en buscador superior. No se eliminan los comandos subyacentes.
- Estudiar: logotipo de Kiremi monocromático y sin fondo sólido del tema.
- Se conservan perfiles, apuntes, temas, membresías, sincronización y recursos existentes. Sin migración de datos.
- Actualización de identificación, caché y pruebas.
- Verificación: suite Node y arranque local. Prueba visual automatizada preparada para 1440, 834, 390 y 320 px; no ejecutada por falta de Chromium en el entorno. 
