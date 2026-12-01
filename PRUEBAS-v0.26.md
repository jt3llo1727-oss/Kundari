# Validación de v0.26
- npm run check: aprobado.
- npm test: 241/241 (238 anteriores; tres pruebas de contratos añadidas; cuatro expectativas de caché actualizadas).
- modern26_isolated.py: aprobado en Chromium. Comprueba inicio limpio, modos de barra, favoritos, subpáginas y vínculo al padre, creación y cambio de vista de colección, conservación del texto al cambiar la vista, navegación de módulos y vista móvil. Usa almacenamiento y respuestas de servidor simulados; no verifica voz, Ollama real ni persistencia IndexedDB real.
- Conservación de archivos y acciones: comparación con ZIP v0.25, ver informe de empaquetado.
- Pendiente: prueba manual de arrastre de favoritos, portadas importadas, formatos de exportación, renderizado Safari, rendimiento y accesibilidad completa, widgets nativos y rediseño de modelos de mascotas. No usar como servicio comercial sin auditoría.

Comparación: 260/260 archivos previos presentes; 202/202 etiquetas de acciones previas presentes. Identidades oficiales, núcleo IA y módulo storage.js idénticos byte a byte. Esto no demuestra que todas las rutas funcionales hayan sido probadas.
