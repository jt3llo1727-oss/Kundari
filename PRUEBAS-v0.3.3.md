# Pruebas v0.3.3
- npm run check: correcto.
- npm test: 62/62 aprobadas.
- tests/toolbar_isolated.py: controles conservados, negrita, alineación tras cambio de categoría, tres ubicaciones a 1440/1280/1024/390 px, enfoque y conservación de HTML mientras cambia la disposición, texto conservado al salir y volver a la nota, preferencia de ubicación conservada en estado local. Sin excepciones JS.
- tests/editor_isolated.py: fuente, favoritos, paginación, filas, bloques, configuración, DOCX ZIP/XML y cambio de mascota. Correcto. Importación opcional de fuente no repetida.
- Chromium en DOM aislado con almacenamiento simulado. No certifica Safari, IndexedDB real, service worker ni dispositivos iOS. El HTML puede normalizarse mediante el sanitizador existente al reabrir la nota; no se modificó ese mecanismo.
