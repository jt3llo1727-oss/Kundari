# Pruebas v0.3.1
- npm run check: correcto.
- npm test: 62/62 aprobadas (56 anteriores y 6 nuevas).
- DOM aislado Chromium/Playwright, almacenamiento simulado: catálogo, búsqueda sin acentos, muestra personalizada, favoritos, aplicación de fuente al texto, persistencia del formato al pasar a paginado, importación de una TTF local de prueba (no se distribuye), paginación, tablas, bloques, DOCX y cambio de mascota. Correcto.
- La prueba DOM no certifica persistencia real de IndexedDB, Safari ni dispositivos iOS. La prueba de importación utiliza una fuente de prueba local mediante KUNDARI_TEST_FONT; no incluye el archivo en el proyecto.
- La validación de importaciones no sustituye la revisión de licencia. Las familias del sistema dependen del equipo; no se garantiza fidelidad fuera de Kundari.
