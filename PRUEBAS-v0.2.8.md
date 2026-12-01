# Kundari v0.2.8 — Pruebas y límites

- npm test: 45 aprobadas, 0 fallos (incluye selección, atlas, transparencia, caché y sincronización por distancia del mapache).
- npm run check: sintaxis correcta.
- Servidor local: seis recursos nuevos o modificados comprobados por HTTP y comparación exacta de bytes.
- Vista previa GIF preparada con los mismos 12 fotogramas del atlas, alineados por su línea de suelo.
- No se ha probado la interacción completa en Safari. El ciclo ilustrado no es una captura de movimiento real.
- El mapache se añade a los tres animales anteriores sin cambiar el esquema de almacenamiento. Si el atlas no carga, se muestra su retrato estático.
- Saltos y ascensos reutilizan los fotogramas de marcha; todavía no hay secuencias específicas de sueño, salto o escalada. Se mantiene Cerbero vectorial.
- Realizar copia de seguridad antes de actualizar; usar el mismo navegador y origen para conservar datos locales.
