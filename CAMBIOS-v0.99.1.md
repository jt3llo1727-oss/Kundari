# Kundari 0.99.1 — Refinamiento de interfaz

Base: 0.99.0. Sin migraciones SQL nuevas ni cambios de precios.

- Sincronización: retirada de cabecera general, incluida la del editor; icono independiente en pie lateral, con estado accesible y enlace a cuenta. Perfil inferior informativo, no botón. Reintento de guardado conservado.
- Editor: ajustes de jerarquía, pestañas y distribución de herramientas sin cambiar su funcionamiento.
- Ajustes: acceso único a cuenta, seguridad y almacenamiento, conservando las tres pestañas internas. Controles compactos de cuenta, ayuda y datos; eliminación de resultados vacíos visibles.
- Mi mundo: prendas en Su rincón, sin pestaña Vestidor duplicada. Constelación adaptada al tema. Sol minimalista, sol completo y llama intactos; nuevos SVG para laureles, flor y Cerbero.
- Agenda: contraste de fechas y selección semanal/mensual. Estudio: superficies y texto más nítidos; plan diario refinado. Instrucciones visuales divididas en tres pasos.
- Kiremi: costos dentro de opciones, historial y controles reorganizados. Estado de IA no disponible conservado como diagnóstico; no implica pérdida de conexión a Internet. No se modificó la configuración del motor.
- Mi membresía: presentación de siete planes, acceso principal a pedidos y detalles secundarios desplegables. No se modificaron enlaces ni precios. Pagos permanecen desactivados por defecto, no se activa el acceso premium efectivo.
- No se rediseñaron Inicio, Invita y gana, Concentración ni Acerca de (excepto versión).

## Verificación
- npm test: 767/767, sin fallos ni omitidos.
- npm run check: correcto.
- Prueba aislada Chromium: ajustes/membresía, Agenda y aprendizaje visual, 390 y 1440 px. No equivale a prueba real en Safari o Render. Las demás superficies requieren inspección visual adicional.
- Actualización de una prueba que antes exigía perfil inferior clicable; los SVG enviados coinciden con sus generadores.

## Pendientes
Verificar disponibilidad real de Kairumi en Render, activación efectiva de membresías, conciliación de Mercado Pago y revisión en dispositivos reales. No se realizaron cobros ni se cambió la configuración del servidor.
