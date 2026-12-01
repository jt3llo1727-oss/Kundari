# Kundari v0.2.9 — Pruebas y límites

- npm test: 49 aprobadas, 0 fallos.
- npm run check: sintaxis correcta.
- Atlas PNG RGBA de Cerbero: 12 fotogramas de 352 × 264, línea de suelo común y sin recortes de alfa. GIF de referencia generado a partir de los mismos fotogramas.
- Servidor local comprobado por HTTP y comparación exacta de bytes para nueve recursos, incluidos los cuatro atlas de marcha.
- No se ha probado la interacción completa en Safari. Las poses son ilustraciones generadas, no animación biomecánica medida. El salto y la escalada reutilizan poses de marcha; el descanso es una pose de pie. No hay movimientos independientes de cabezas ni accesorios.
- No se modificó el almacenamiento; exportar copia de seguridad antes de actualizar y usar mismo origen/navegador.
