# Kundari v0.2.4 — Pruebas y límites

- `npm test`: 25 pruebas aprobadas, 0 fallos. Incluyen estado local, notas, tarjetas, almacenamiento de mascotas, preferencias, límites de pantalla y cuatro patas articuladas, continuidad del ciclo, salto y descanso.
- `npm run check`: sintaxis correcta de ferret-rig.js, pet-motion.js, app.js y server.mjs.
- Servidor Node en puerto temporal 4184: entrega correctamente ferret-rig.js.
- Chromium: apertura de la aplicación completa bloqueada por política del entorno (`ERR_BLOCKED_BY_ADMINISTRATOR`). No se verificó el flujo completo en Safari. La prueba reproducible está en `tests/motion_browser.py`.
- Render aislado del código SVG en Chromium: 12 fotogramas del ciclo de marcha generados correctamente. La vista GIF es una demostración aislada ampliada, no captura de la app instalada.
- No se modifica el esquema IndexedDB ni el puerto habitual. Los perfiles anteriores se conservan; si alguien eligió Terry seguirá siendo su nombre personal. Los nuevos perfiles usan Kiremi.
- El hurón ambulante es una ilustración vectorial nueva, inspirada en la paleta y accesorios del retrato aprobado. No es idéntica al PNG. Camina con cuatro patas articuladas, parpadea, recoge las patas al brincar, baja el cuerpo al descansar y gira al trepar por los bordes. Cerbero y camaleón mantienen su animación anterior. La trepa no detecta objetos internos. Lectura, sueño avanzado, accesorios intercambiables y conexión con Kairumi siguen pendientes.
- Antes de actualizar: exporta una copia de seguridad; conserva la carpeta anterior. Usa el mismo navegador, perfil y dirección local.
