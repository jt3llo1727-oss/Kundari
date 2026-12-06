# Kundari 0.99.40 R4 — corrección del editor lateral de Inicio

- Barra superior de seis categorías con distribución equitativa; pestañas de documentos compactas y panel lateral ajustable.
- Texto: controles de fuente, tamaño editable con flechas integradas, historial y dos filas de iconos.
- Color: selector Texto/Resaltador en la misma línea y una sola cuadrícula de colores, con blanco visible, colores iniciales moderados y edición individual mediante selector y HEX. Se conservan las paletas ya guardadas; Restaurar vuelve a los nuevos colores iniciales.
- Organización: alineación por iconos, listas, sangría e interlineado, con controles de precisión existentes.
- 42 estilos: 10 básicos, 10 decorativos adaptados al tema, 12 académicos con símbolo y línea inferior y 10 especiales. Búsqueda, favoritos y estilos personales. Los estilos se aplican al documento y sus clases se conservan al guardar.
- Revisión: ortografía del navegador, preferencia de autocorrección e idioma, búsqueda/reemplazo integrada en el mismo lateral, diccionario personal y estadísticas. Gramática no disponible hasta integrar un motor real; el diccionario guardado no altera el del navegador.
- La mascota flotante no cubre las herramientas mientras el panel está abierto. Su configuración se conserva.
- No se modificaron cuentas, membresías, sincronización, apuntes guardados, datos privados, infraestructura ni materiales de biblioteca.
- Validación: análisis sintáctico y 896 pruebas automatizadas Node en la copia reconstruida (895 aprobadas, 1 omitida, 0 fallos). El ensayo visual/funcional Playwright se incluye, pero no pudo ejecutarse por ausencia de Chromium local. La equivalencia visual con las referencias y la interacción real quedan pendientes; instalar primero en rama de prueba.
