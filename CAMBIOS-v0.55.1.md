# Kundari v0.55.1 · Kairumi Paquete 08

- Vista previa oficial ajustada al ancho hasta 150 %, con opciones completa, 100 %, 125 % y 150 %, desplazamiento interno y ventana de mayor tamaño.
- 30 plantillas oficiales: franja de tres campos editables específicos para cada plantilla; se mantienen identificadores y bloques originales. No es una reconstrucción integral del catálogo.
- Biblioteca rápida: menú visual refinado, filas alineadas, símbolos existentes y apertura hacia el interior en las cuatro posiciones.
- En la barra lateral vertical solo se desplaza la navegación; el pie de perfil y guardado queda fijo.
- Adjuntar documentos o audio desde el mismo chat. Audio local mediante Whisper configurado (50 MB máximo); transcripción con marcas temporales y revisión antes de enviar. Hasta 8000 caracteres; para más, adjuntar un fragmento menor. Se mantienen los formatos de documentos e imágenes existentes. No se añadió OCR ni generación de imágenes.
- Actualizaciones: caché de versión, comprobación al registrar el worker y botón de aplicación cuando hay una versión en espera. Antes de aplicar se solicita el guardado del documento. No elimina IndexedDB ni localStorage. Para migrar desde una versión antigua que aún no conoce el botón, puede ser necesario cerrar todas las pestañas de Kundari y volver a abrir o limpiar únicamente la caché, con respaldo previo.
- Pruebas: `npm test`; recorrido aislado de Chromium en `tests/package551_browser.py`. No se verificó Whisper/Ollama real, Safari físico ni el ciclo de actualización de una PWA instalada.
