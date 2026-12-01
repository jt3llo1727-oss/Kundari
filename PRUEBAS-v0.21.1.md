# Verificación v0.21.1
- `npm run check` y `npm test`: 197 pruebas, incluidas 2 nuevas sobre selección de frases y rig visual.
- `python tests/design211_isolated.py`: interfaz Chromium aislada, con almacenamiento simulado. Comprueba selector de mascota, nombre, interruptores y guardado, color, accesorios, habitación, notita de prueba, opción espontánea, gait articulado, modo oculto, anchura móvil y navegación por módulos principales.
- No se esperaron los intervalos de 15–45 minutos en tiempo real; la selección de demora y la no repetición inmediata se prueban unitariamente. No se certifica IndexedDB real, Safari, caché real ni Ollama real.
- Se actualizaron dos expectativas de versión de caché en pruebas antiguas, no se retiraron pruebas de funcionalidad.
- El dinosaurio sigue siendo SVG 2D con sombreado, textura y articulaciones; no un modelo 3D. Se aplica el sistema de diseño transversal por CSS y se reorganizan los ajustes de Kiremi; no se han reconstruido todas las pantallas individualmente.
