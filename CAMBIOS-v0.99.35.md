# Kundari 0.99.35 — Editor con formato fijo y panel de categorías

Base: 0.99.34. La barra de formato permanece visible arriba al cambiar de
categoría. Inicio abre formato avanzado; Insertar, Diseño, Dibujar, Estudiar y
Vista abren el panel correspondiente a la derecha. En pantallas estrechas se
sitúa debajo de la hoja. Los controles de la barra y la navegación mantienen
el color del tema guardado. Se reutilizan las operaciones reales del editor:
títulos, destacados, tablas, columnas, gráficos, dibujo, estudio y exportación.
Se conserva el inspector, el buscador de herramientas, el modo concentración
y las preferencias de ubicación anteriores.

No hay migraciones de datos ni cambios en el protocolo de sincronización.
Los archivos del lector PDF y su motor no se modificaron en esta entrega.

Pruebas: npm test: 857 pruebas (856 correctas, 0 fallidas, 1 omitida).
npm run check: sintaxis comprobada. Se añadió una prueba de navegador para
las pestañas, el formato fijo y las dimensiones de escritorio/tableta/móvil;
no se pudo ejecutar aquí porque Chromium no está instalado. No se ha
validado visualmente en dispositivos reales.
