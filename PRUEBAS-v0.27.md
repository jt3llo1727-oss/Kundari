# Kundari v0.27 — verificación

- `npm run check`: sintaxis de módulos existentes y nuevos.
- `npm test`: 246 pruebas Node (241 anteriores + 5 nuevas); se ajustó la expectativa de caché a 0.27. Incluye jerarquía sin ciclos, rutinas por fecha, agenda y progreso, filtrado de fuentes, persistencia de imagen/enlaces y ruta HTTP de chat multimodal con proveedor web y Ollama simulados.
- `python tests/workspace27_isolated.py`: Chromium aislado, datos y proveedores simulados; creación de cuaderno/subcuaderno, icono visual, nota vinculada, Inicio, horario semanal, rutinas, campana, imagen y TXT dentro del chat, búsqueda interna y enlaces recuperados simulados. Capturas con datos de prueba, no datos del usuario.
- `python tests/modern26_isolated.py`: regresión del editor, favoritos, subpáginas, colecciones, cambio de vista, módulos y móvil. Se añadió la dependencia de workspace27 y se cambiaron los nombres de capturas de prueba para no sobrescribir las anteriores.
- El ZIP conserva todos los caminos de archivos de v0.26. Esto no significa que cada acción esté probada en Safari.

Pendientes: servicios externos reales (clave Brave y Ollama visual), Safari, permisos nativos de notificaciones, persistencia real y migración con datos de usuarios. No se han efectuado cobros, despliegue público ni auditoría de producción.
