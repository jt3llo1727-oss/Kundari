# Kundari v0.28.24 — Creative Studio
Base: v0.28.21, proyecto acumulativo. Iniciar con `npm start`, mismo puerto 4173. Respaldar notas antes de sustituir archivos.

- 0.28.22: lienzo editable como bloque del apunte: figuras, texto, imágenes locales, dibujo a mano alzada, presión de lápiz cuando el navegador la informa, capas de figuras, movimiento, cambio de tamaño, guías, deshacer/rehacer. El documento conserva el modelo de cada lienzo; no se reemplaza por una imagen plana. El lienzo multipágina anterior se conserva.
- 0.28.23: 30 plantillas oficiales renovadas con herramientas reales del editor (títulos, recuadros, tablas, columnas, diagramas, gráficos, desplegables). Exportación HTML y vista previa de impresión incluyen representación SVG de los lienzos. Exportación Word y Markdown no garantizan fidelidad de lienzos ni diseño complejo. Paquetes compartidos de Comunidad siguen simplificando contenido por seguridad.
- 0.28.24: navegación móvil inferior Inicio/Apuntes/Estudio/Agenda/Más; cierre de barra con botón, clic exterior o Escape; barra de herramientas horizontal desplazable y ajustes responsive. Diseño de escritorio preservado.

## Pruebas
- `npm test`: 280 pruebas, comprobar resultado en ejecución.
- `npm run check`: sintaxis de módulos correcta.
- Servidor HTTP local: respuesta 200 con curl. El Chromium del entorno bloqueó la navegación directa, por lo que la interfaz se probó cargando los módulos reales por URL blob, con almacenamiento simulado. Se verificó creación de tres objetos y un trazo, reapertura con modelo idéntico, vista previa sin controles de edición, exportación HTML con SVG y texto, catálogo y navegación de 390 px (sin desbordamiento de Inicio), cierre por botón y clic exterior. Sin errores JS en ese recorrido. No se certifica IndexedDB real, Safari, Apple Pencil físico, Android ni PDF impreso.

## Límites
El lienzo es una región editable de la hoja, no una superposición libre de texto enriquecido en toda la página. No hay OCR manuscrito ni reconocimiento avanzado añadido en esta etapa. La tinta se dibuja por encima de las figuras; no se cambia su orden individual. Las imágenes se limitan a formatos PNG/JPG/WebP de hasta 2 MB en este lienzo. La exportación visual HTML es estática y no vuelve a editarse fuera de Kundari. Las plantillas son ejemplos originales editables, aún no una colección de cuadernos completos. Ajustes móviles iniciales, pendiente revisión de teclado, orientación, tablet, gestos y pantallas reales. No se han modificado las mascotas ni Focus Rewards.
