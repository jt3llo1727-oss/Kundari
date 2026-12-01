# Verificación v0.4.3

- `npm run check`: comprobación de sintaxis JavaScript aprobada.
- `npm test`: 89 pruebas aprobadas (82 previas y 7 nuevas). Se actualizó la expectativa de versión de caché.
- `python tests/word_isolated.py`: Chromium con almacenamiento simulado. Prueba reemplazo literal, restauración, cambio de mayúsculas conservando negritas, estadísticas, símbolos, referencias y navegación de las diez categorías en 3 anchuras y 2 posiciones de barra. No es una prueba de Safari, IndexedDB ni service worker.
- Los módulos de biblioteca, facturación de demostración, mascotas, editor creativo y almacenamiento conservan su implementación anterior. No se repitió aquí cada prueba de interfaz histórica.
- Limitaciones: paginación horizontal; referencias manuales; no notas al pie automáticas, control de cambios ni bibliografía automática. Panel independiente de recursos Canva, lienzo libre y paginación vertical quedan pendientes. No se verificó el motor PDF opcional ni los cobros reales.
