# Kundari v0.16 — pruebas y alcance

- `npm run check`: aprobado.
- `npm test`: 185 pruebas aprobadas (183 anteriores, con actualización de la expectativa de versión de caché; 2 nuevas sobre comandos visuales y validación de registros).
- `python tests/experience_isolated.py`: aprobado: galería, cambio de lomo, creación de materia con sugerencias, 4 recientes, búsqueda, Cards, Pages, columnas 70/30, ajuste de guía, hojas horizontales y guardado, enlace a página, pestañas, búsqueda global, lectura dividida, Kanban, tabla y ancho móvil.
- Regresiones aisladas aprobadas: editor profesional, centro de estudio y cuadernos manuscritos. Las pruebas de Craft y personalización se adaptan a los nuevos accesos; consulte resultados al ejecutar sus scripts.
- Las pruebas aisladas ejecutan JS/CSS de producción en Chromium con almacenamiento simulado. No certifican Safari, IndexedDB real, SW offline, exportación de nuevos bloques, fidelidad gráfica de todas las portadas, precisión de todas las guías ni todos los flujos de arrastre. No se ejecutó la totalidad de scripts de interfaz históricos. No hay cambios en Kairumi, pagos ni servidor comercial.
