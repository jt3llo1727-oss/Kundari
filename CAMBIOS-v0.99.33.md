# Kundari 0.99.33 — Editor organizado (candidata de prueba)

Actualización incremental de 0.99.32. No reemplaza biblioteca, recursos, contenido ni módulos de sincronización.

- Cinta superior con seis pestañas: Inicio, Insertar, Diseño, Dibujar, Estudiar y Vista.
- Acciones principales agrupadas por categoría, iconos y nombres, opciones menos frecuentes desplegables.
- Inicio mantiene controles de uso frecuente y permite abrir Más formato. Los grupos de párrafo y listas se trasladan al panel avanzado en espacios estrechos, sin duplicarlos.
- Dibujo abre el lienzo existente con la herramienta elegida. Estudio abre las secciones reales de tarjetas, examen, mapa editable, ficha y repaso oral.
- Contraste de pestañas basado en el color activo del tema. Sol de Kairumi contenido en su propio icono.
- Selección de párrafos admite texto directo, además de bloques.
- Se conserva identidad, marmoleados, temas y datos.

## Verificación
Las pruebas automatizadas Node comprueban el código y la lógica existente. La prueba de navegador adjunta requiere Chromium/Playwright. No debe promoverse a producción hasta verificar visualmente las tres dimensiones y comprobar sincronización con la cuenta real.
