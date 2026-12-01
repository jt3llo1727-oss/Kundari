# Kundari v0.28.21 · Advanced Editor Studio
Base acumulativa v0.28.18. Se conserva el servidor y el enlace http://127.0.0.1:4173/.

## Cambios
- 0.28.19: catálogo Editor avanzado, títulos (banda, marco, línea, centrado), recuadros, columnas, desplegables, barra contextual de estilo, movimiento entre hermanos, duplicación y agrupación con el siguiente bloque; estilos reutilizables locales. El organizador existente permite arrastrar bloques de primer nivel.
- 0.28.20: estilos de celda/fila/columna/encabezado/tabla, relleno, bordes y fondos alternos; inspector de imagen con forma, giro, opacidad, borde y ancho; decoración de etiquetas, cintas y divisores. Conserva recorte y ajuste de texto existentes. Acceso al lienzo creativo con figuras y capas, que inserta su resultado como imagen, no como capas editables sobre el texto.
- 0.28.21: cadenas de conceptos y gráfica horizontal de barras con formulario de edición de datos. Accesos al editor de ecuaciones e interactivos ya existentes. Las barras aceptan datos no negativos; las cadenas son lineales, no mapas de nodos libres.
- Novedades actualizadas con capturas reales. Caché nueva.

## Verificación
- npm run check y npm test (277 pruebas). Cinco pruebas nuevas de validación y generación de HTML.
- Chromium con almacenamiento simulado: creación de cuaderno, acceso a catálogo, títulos, recuadros, modificación de color/borde/sombra, guardado de estilo, duplicación y movimiento, edición de gráfica, diagrama, columnas 60/40, estilo de tabla y re-render de HTML sin errores de consola. No equivale a validar IndexedDB real, Safari ni otros dispositivos.
- Pendientes: arrastre directo en toda la hoja, agrupación múltiple y desagrupación general, lienzo libre nativo sobre la hoja con capas, gráficos de línea/pastel, conectores arbitrarios y LaTeX completo, inspector de estilos para toda clase de objetos, accesibilidad y exportación fiel. No se ha rediseñado la distribución del editor existente ni las mascotas. No se han sustituido los módulos de Agenda/Estudio/Biblioteca ni las 30 plantillas; su renovación profesional sigue pendiente.
- Antes de sustituir la carpeta, exportar un respaldo de apuntes. No borrar almacenamiento del navegador.
