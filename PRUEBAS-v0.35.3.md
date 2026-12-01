# v0.35.3 · Kiremi Natural Motion
Base acumulativa: Kundari-v0.35.2. Puerto local 4173 sin cambios.
- Nuevo reloj 2D de compañía con reposo, parpadeo, gesto por especie, descanso prolongado y despertar breve. Pausa sin avance temporal y limitación de saltos de tiempo. La respiración deforma suavemente la parte superior del sprite, con los apoyos inferiores fijos. No se mezclan dos siluetas.
- Vista de prueba Compañía natural, acciones individuales y Pausar. Se conserva Refinado 0.35.2 y anteriores. El nivel de actividad controla intervalos; el modo de movimiento reducido o foco detiene el ciclo flotante.
- Se reutilizan los cuatro atlas RGBA originales. No se ha construido un rig 3D; las caminatas de cuatro fotogramas y las transiciones de poses siguen siendo experimentales. No hay desplazamiento autónomo en el nuevo estilo. No se certifica anatomía de todos los cuadros ni accesorios separables.
- `npm test`: 444 pruebas; `npm run check`: sintaxis aprobada; `python tests/kiremi-motion353_browser.py`: prueba aislada Chromium de carga, transparencia y pausa, sin error JS. No es una prueba de toda la app ni de Safari/iPad.
