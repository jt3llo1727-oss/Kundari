# v0.35.6 — Kiremi Gentle Motion
Base acumulativa: v0.35.5. Mismo origen local, puerto 4173. Respaldar antes de actualizar.

Ajustes → Mi mascota → Estilo visual → Gentle Motion. El nuevo motor restringe la deformación de respiración a una banda corporal, fija cabeza y patas fuera de ella, varía los intervalos de descanso por nivel de actividad y evita avanzar el reloj tras una suspensión prolongada. El camaleón ya no ejecuta aseo de mamífero. Sentarse vuelve a reposo por una secuencia de retorno. La versión anterior Motion Studio sigue seleccionable; se preservan los atlas y el laboratorio de caminata.

No se han generado nuevos modelos 3D ni nuevos fotogramas: se conservan los recursos existentes. La respiración sigue siendo deformación 2D, no movimiento anatómico articulado. Los recortes, las caminatas y las transiciones no están validados anatómicamente. No se ha comprobado la interfaz en Safari ni iPad. Pruebas automatizadas y sintaxis: consultar resultado de npm test y npm run check.

Pruebas de esta entrega: 459/459; sintaxis correcta. Chromium aislado: cuatro atlas reales, transparencia, pausa y reanudación sin errores de JavaScript.
