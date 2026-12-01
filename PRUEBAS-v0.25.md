# Kundari 0.25 — comprobaciones
- `npm run check`: aprobado.
- `npm test`: 238/238 aprobadas (235 anteriores + 3 nuevas). Se actualizaron las expectativas de versión de caché.
- `python tests/experience25_isolated.py`: aprobado, Chromium aislado, almacenamiento y modelo simulados. Verifica inicio limpio, alternativa sin mascota, nombre de mascota elegido, mismo historial entre identidades y vistas, revisión, opciones plegables y micrófono visible en móvil. Las imágenes estáticas se incrustan en la prueba para suplir el bloqueo de navegación HTTP.
- Sin ejecución de Safari, IndexedDB real, Ollama real, dictado audible o widgets nativos. No se realizó auditoría de seguridad externa. Las mascotas conservan los modelos existentes; retoques de presentación y movimiento, no nuevos modelos 3D.
- Actualizar sin borrar datos, conservar respaldos generales y exportación de Kairumi; mantener origen y perfil de navegador. Con servidor detenido conservar `~/.kundari-data` o la ruta configurada. No usar cuentas distintas en el mismo perfil suponiendo aislamiento de notas privadas.
