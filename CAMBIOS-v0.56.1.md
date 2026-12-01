# Kundari 0.56.1 — Paquete 18 · Vestidor de Kiremi

- Actualiza Mi pequeño mundo > Vestidor con cuatro prendas de cuello superpuestas: pañuelo, moño, collar y broche solar; modo Original sin superposición.
- Seis colores y un selector de color personalizado, independientes del tono del animal y del emblema anterior.
- Guarda las opciones por especie y conserva la configuración previa de hábitat y accesorios. Restablecer afecta solo a la mascota seleccionada.
- Registra las prendas en los 16 fotogramas de los cinco atlas actuales; se dibujan en el canvas del hábitat y del acompañante animado. No sustituye ni modifica los archivos gráficos originales. El modo de ilustraciones antiguas y las miniaturas estáticas no incorporan las nuevas prendas.
- Controles de expresión adicionales en el vestidor, mediante las animaciones existentes (alegría, curiosidad, bostezo); sin crear nuevas animaciones.
- Galería adaptable a móvil, previsualización y caché offline actualizada.
- La ropa original está integrada en los sprites; no es posible quitarla ni sustituir conjuntos completos todavía. Los anclajes son aproximaciones 2D por fotograma, pendientes de revisión estética individual y pruebas físicas iOS.
- No se activan cobros. Sin cambios en el editor, cuentas, sincronización, servidor IA ni enlaces.

Pruebas: npm test, npm run check, tests/package561_browser.py (Chromium aislado, almacenamiento simulado, atlas reales; comprobación de cambio de canvas y preferencias por especie). Para iniciar: npm i && npm run start:ia:cel.
