# Kundari v0.3.0 — Pruebas y límites
- `npm run check`: aprobado.
- `npm test`: 56 pruebas aprobadas, 0 fallos (49 anteriores, con expectativa de versión de caché actualizada; 7 nuevas).
- `tests/editor_isolated.py`: aprobado en Chromium, con código y estilos de producción adaptados a un entorno DOM aislado y almacenamiento simulado. Verificó siete páginas para un documento largo, regreso a continuo sin perder texto, inserción de fila, bloque de columnas y conservación de contenido al cambiar formato de hoja, estructura ZIP/XML de DOCX y cambio inmediato de mascota; sin excepciones JS. No equivale a una prueba completa de navegador, no valida IndexedDB, SW, imágenes de marcha ni compatibilidad de Word real.
- La prueba completa `tests/browser_smoke.py` no pudo navegar al servidor: Chromium devolvió ERR_BLOCKED_BY_ADMINISTRATOR. No se ha probado Safari, iPad ni iPhone.
- El DOCX fue validado como paquete ZIP/XML con texto y tabla, no abierto en Microsoft Word. El flujo CSS fragmentado no es un motor de paginación profesional completo. Lienzo, recorte y todas las combinaciones de herramientas requieren pruebas adicionales.
- Se conserva origen, esquema de almacenamiento, funcionalidades y recursos de mascotas de v0.2.9. Haz respaldo antes de actualizar.

- Servidor HTTP: 41 recursos de la caché verificados byte a byte, incluidos los cuatro atlas y los nuevos módulos.
