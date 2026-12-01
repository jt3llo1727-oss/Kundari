# Pruebas v0.27.1
- `npm run check`: aprobado.
- `npm test`: 248/248; incluye las 246 pruebas de v0.27 y dos nuevas verificaciones de identidad y estantería.
- `python tests/workspace27_isolated.py`: regresión de estantería, iconos, subcuadernos, nota vinculada, Inicio, horario, rutinas, avisos, imagen, web y búsqueda del chat; aprobada.
- `python tests/visual271_isolated.py`: sol completo, navegación anidada, vista de lista/cuadrícula, ancho persistente, conservación del nodo y texto del editor al expandir/contraer el árbol y menú móvil; aprobada.
- Conservados los 268 archivos y los 222 identificadores de acciones (casos del despachador) de la v0.27. Comparación de bytes sin cambios en las mascotas, iconos corporativos, almacenamiento y motor conversacional comprobados.
- Pruebas de interfaz: Chromium con almacenamiento y proveedores simulados; capturas con materias ficticias. No se verificó Safari ni modelos reales, servicios externos, permisos de micrófono o IndexedDB real. Los cambios no sustituyen la validación integral de cada herramienta.
- Estado: piloto local, no producción.
