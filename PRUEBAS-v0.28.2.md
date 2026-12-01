# Kundari v0.28.2 · verificación

Base acumulativa: v0.28.1. No se altera el esquema de datos ni el identificador de almacenamiento. Respaldar datos generales, chat y servidor antes de actualizar.

- `npm run check`: aprobado.
- `npm test`: 248/248.
- `python tests/editor282_isolated.py`: aprobado en Chromium (almacenamiento y proveedor simulados). Formato, paleta, inserción rápida (apertura del diálogo de tabla), subpágina, árbol contextual, acceso a menú global, herramientas completas, tres vistas, barra lateral, contenido conservado.
- `python tests/visual282_isolated.py`: aprobado. Cuadernos anidados, expansión sin remontar editor, lista y portadas, ancho lateral, identidad y móvil. La prueba anterior se conserva; la nueva abre explícitamente Todos los cuadernos antes de expandir el árbol.

No se probaron todos los módulos de forma exhaustiva ni Safari, IndexedDB real o IA externa. La referencia gráfica se conserva como orientación, no como plantilla impuesta a notas previas. El motor de maquetación y posicionamiento de imágenes no cambia.
