# Kundari 0.99.59 · Paquete 8 — Productividad inteligente (primera revisión)

Base acumulativa: `Kundari-paquete-07-v09955.zip`. Puerto de desarrollo: 4173. No se activan servicios, compras ni pilotos nuevos. No se cambian los precios o cuotas de IA, ni se requieren migraciones nuevas.

## Entregado
- 0.99.56: ampliación de `profile.captures9912`, no una segunda bandeja. Captura de texto (idea, pendiente, enlace como texto, pregunta para Kiremi); conversión explícita a apunte o pendiente, conservando el texto original en el recurso. Capturas antiguas siguen disponibles. Accesos en Inicio, Productividad, directorio/buscador de herramientas y menú Añadir contenido. No se envía texto a IA. Límites heredados: 200 capturas, 2000 caracteres cada una.
- 0.99.57: propuesta local de plan flexible; minutos disponibles indicados por el usuario, prioridad y fecha, duración configurable (25 min por defecto), preferencia opcional de ritmo (para desempatar, tareas más cortas con ritmo bajo). Solo pendientes flexibles vencidos, de hoy, sin fecha o planificados expresamente para hoy. Excluye horarios fijos, eventos, tareas hechas y ejemplos. Selección explícita y registro de hasta 30 planes anteriores en el perfil. No modifica fechas límite ni horarios; los elementos no elegidos se conservan. El plan vive en Productividad inteligente, no se inserta automáticamente en el calendario.
- 0.99.58: modo Una cosa a la vez conectado a pendientes y pasos `steps9912` existentes. Crear y marcar pasos, completar pendiente, pausar para continuar, retirar del plan flexible, abrir apunte asociado y configurar temporizador opcional existente. No exige temporizador.
- 0.99.59: Continuar muestra último apunte, actividad pendiente elegida y examen en curso; el usuario puede ocultar esta información, sin apertura automática. Se guarda en el perfil del espacio de trabajo existente. No se garantiza restauración de cursor, página PDF, audio o continuidad entre dispositivos sin validar sincronización real.

## Verificación
- `npm run check` y `npm test` (885 pruebas, 5 nuevas). Se actualizaron únicamente referencias de versión de pruebas anteriores, sin retirar pruebas.
- `tests/productivity9959_browser.py`: Chromium aislado, almacenamiento y servicios simulados, verifica captura a apunte, propuesta, conservación del horario fijo, aceptación, pasos, pausa y visibilidad de continuidad. Ventanas de 1440×900 y 390×844; capturas de datos de prueba. No son pruebas de Safari o iOS físicos.
- Recursos gráficos originales intactos (comparación por SHA-256 con paquete 7); no se eliminan archivos previos.

## Limitaciones
No implementa todavía captura directa de fotografías, archivos binarios o grabaciones desde la bandeja, menú de compartir nativo, conversión a eventos/recursos de estudio, clasificación por IA ni reorganización de horarios reales. No hay automatizaciones en segundo plano. Historial de planes guardado internamente; interfaz de restauración del historial pendiente. Continuidad detallada y sincronización real requieren pruebas con cuentas y dispositivos. Los pilotos de IA y colaboración y las integraciones pendientes anteriores conservan su estado. No se publicaron cambios en Render.
