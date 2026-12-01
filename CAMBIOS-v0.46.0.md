# Kundari v0.46.0 · Paquete 01: Renovación
Base acumulativa: v0.42.0. Puerto 4173 y almacenamiento anterior conservados.

- Biblioteca: encabezado compacto, búsqueda de colecciones, ejemplos y recientes plegables, conserva botones Mis apuntes/Mis archivos y el diseño y editor originales de colecciones.
- Planes y pagos: todas las opciones de demostración dentro de Ajustes; se elimina el acceso redundante del menú. Los accesos antiguos conducen a ese apartado.
- Productividad: Mi día con pendientes reales de la agenda, hasta tres prioridades, pendientes atrasados, bandeja de pendientes, métricas, acceso a agenda y concentración; se conserva el tablero de proyectos, tabla y tarjetas.
- Concentración: temporizador circular, duraciones configurables, selección de materia, registro de modo y materia de la sesión, gráfica últimos siete días e historial. Pantalla completa y ruido marrón local opcional. Conserva temporizador en navegación.
- Constancia y recompensas: propuesta aprobada de $0.25 MXN por bloque completo de 30 minutos verificados, máximo $15 por renovación mensual; mensualidad $149, mínimo ilustrativo $134. La actividad local no acredita descuentos reales; simulación separada y saldo verificado en cero. Validación del servidor y facturación pendientes.
- Editor: accesos rápidos a modos y herramientas favoritas existentes; conserva editor avanzado y todas las funciones. Perfil: encabezado con inicial y rol. Widget Kiremi: no se añade a Inicio por defecto en perfiles nuevos y se añade botón para quitarlo directamente, conservando preferencias existentes.

## Verificación y pendientes
`npm run check` correcto; 535/535 pruebas Node. Chromium aislado con almacenamiento simulado: búsqueda de colecciones, planes en Ajustes, ausencia inicial de widget, prioridad y completar pendiente, simulación y arranque/pausa del temporizador; sin errores de página. No se verificaron sonido, pantalla completa, perfil y accesos del editor de extremo a extremo, dispositivos físicos, Safari, cobros ni servidor de recompensas. No se implementan aún la matriz Eisenhower, hábitos nuevos, sugerencias inteligentes automáticas, cronómetro ascendente o todos los ambientes sonoros propuestos. La renovación de editor y apariencia es incremental, no rediseño total.
