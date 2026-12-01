# Verificación v0.8
- `npm run check`: aprobado.
- `npm test`: 142/142 (135 anteriores y 7 nuevas).
- `tests/academic_isolated.py`: aprobado en Chromium con almacenamiento simulado. Creación de semestre, clase, tarea/examen, completar y editar actividades, calificación ponderada 70/30 con meta, calendario, reapertura en la misma sesión y ancho móvil. Captura del código real con datos de prueba y recursos locales insertados en el entorno aislado.
- Regresiones `personalization_isolated.py` y `study_isolated.py`: aprobadas.
- Pendiente: prueba integral en Safari, IndexedDB real y migración de respaldo en el dispositivo. No se verificó cada flujo histórico de extremo a extremo. No hay notificaciones del sistema, integración externa, pagos reales ni IA Kairumi.
