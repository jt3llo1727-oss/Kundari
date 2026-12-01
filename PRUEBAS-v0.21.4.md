# First Experience — validación de entrega

- `npm run check`: aprobado.
- `npm test`: 216/216 aprobadas (211 anteriores y 5 nuevas).
- `tests/first_experience_isolated.py`: aprobado, interfaz real en Chromium con almacenamiento simulado. Inicio limpio, único cuaderno y apunte de introducción, recorrido completo y omitible, 12 guías y búsqueda, repetición, eliminación sin regeneración, reapertura con estado guardado, conservación de datos antiguos y ancho móvil. Capturas con recursos locales incrustados para la prueba.
- `tests/audio_learning_isolated.py` y `tests/personal_isolated.py`: aprobados, con almacenamiento, voces y respuestas de Ollama simulados según cada prueba.
- `tests/first_experience_browser.py`: no pudo ejecutarse aquí por ERR_BLOCKED_BY_ADMINISTRATOR en navegación HTTP local. Incluido para validación fuera de este entorno. No se verificaron IndexedDB real, Safari ni service worker real.
- Sin cambio de origen, nombre de IndexedDB o versión de respaldo. No se realiza migración destructiva; solo se crea un espacio inicial si no existe estado. La fábrica de demostración se conserva únicamente como fixture de pruebas, no en la interfaz de producción. Los datos de muestra existentes no se borran.
- Alcance de cuentas: perfil local del navegador. Aislamiento comercial por cuenta, nube, votaciones y Kundari Voice pendientes de v0.23. Los cambios de esta entrega no activan ninguna infraestructura pública ni pagos.
