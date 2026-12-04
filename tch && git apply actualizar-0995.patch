# Kundari 0.99.5 — Ajustes y compra directa

Acumulativa desde 0.99.3 (también existe un parche incremental desde 0.99.4). No requiere nueva migración SQL. Conserva datos y funciones existentes.

- Cabeceras: se unifican tamaño, color y alineación de los módulos; Agenda y Concentración comparten el mismo margen. No se modifica el orden de widgets ni las materias.
- Ajustes: contraste de navegación y selecciones; Soles y ganancias arriba del perfil (sin inventar saldo real); cerrar sesión y entrada de fundadora dentro del perfil. Cuenta y sincronización se consulta en el panel de Ajustes sin abrir un modal de cuenta; otras acciones específicas todavía pueden abrir diálogos.
- Apariencia: secciones con tarjetas, vista previa, colores y símbolos originales, mejor distribución de modos, fondos, conversación, posición, barra lateral, iconos y tipografía. Las opciones del Dock y su organización se muestran solo cuando la navegación está abajo.
- Compra: Pagar con Mercado Pago registra el pedido internamente y redirige al enlace del plan devuelto por el servidor y comprobado contra el catálogo. Solo opera en mp-review habilitado; simulaciones no generan cobros, fundadora no necesita comprar y pedidos pendientes requieren revisión para evitar pagos duplicados. La conciliación sigue siendo manual. No se incorporaron API de Mercado Pago ni webhooks; no hay recargas o retiros reales.
- Se mantienen Inicio, fondo global, menú Biblioteca, alias reservado de fundadora y acceso al piloto de IA de 0.99.4. La IA conserva límites de piloto. Render y las claves reales no fueron verificados aquí.

## Antes de estudiar
Publica el parche que corresponda a la versión instalada. En Render verifica la publicación 0.99.5 y las variables guardadas. Inicia sesión con tu cuenta de fundadora existente (alias Kundari.ceo); no compres un plan. Prueba Kairumi. Si aparece un error de proveedor, revisa facturación API, modelo disponible y logs sin revelar claves. No habilites mp-review hasta confirmar los enlaces, la cuenta receptora y la vigencia que se concede tras conciliación. Consulta CAMBIOS-v0.99.4.md para configuración de Render.

## Validación
773 pruebas automatizadas superadas en la suite; tres pruebas nuevas para compra directa. Sintaxis comprobada. Chromium aislado a 390 y 1440 px, con respuestas de cuenta simuladas: menú condicional del Dock, cuenta integrada, perfil y alineación Agenda/Concentración. No se hizo prueba exhaustiva de los 16 temas, Safari, dispositivo físico, API real, ni cobros reales. No se modificó Render. El servicio de pagos automático, recargas reales, retiros, recompensas monetarias y funciones IA avanzadas no están terminados.
