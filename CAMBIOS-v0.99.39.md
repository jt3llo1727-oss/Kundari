# Kundari 0.99.39 — Editor: cinta de formato y estilos
- Inicio: distribución horizontal en grupos (historial, estilos, fuente, texto, párrafo y listas). La cinta se reorganiza en líneas cuando falta ancho.
- Tamaño en puntos editable, con un único botón de tamaños frecuentes. Las funciones de subíndice, superíndice, sangrías y alineación permanecen en la cinta.
- Galerías compactas de estilos, fuentes e interlineado, sin abrir un panel lateral de formato básico. Las herramientas creativas complejas conservan sus editores existentes.
- Pestañas y estados activos utilizan los colores de navegación configurados. Se conserva la personalización y las acciones del motor editorial.
- Sin cambios de lógica de cuentas, sincronización, planes ni datos. Los cambios de servidor son únicamente la identificación de versión.
- Pruebas: ejecutar npm run check y npm test. El guion de navegador tests/editor9937_browser.py incluye comprobaciones de los nuevos controles; en el entorno de empaquetado no se pudo ejecutar Chromium (ejecutable ausente), por lo que la validación visual final queda pendiente.
