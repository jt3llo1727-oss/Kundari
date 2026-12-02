# Kundari v0.99.2 — Personalización y membresías

Base: 0.99.1, incluye sus correcciones. Parche acumulativo disponible desde 0.99.0. No hay migraciones SQL nuevas.

- Menú Más en celular: tarjetas de dos columnas, iconos adaptados al tema, búsqueda local por nombre y acceso a las herramientas existentes. Conserva la navegación inferior existente; no se añade otro acceso independiente al perfil ni búsqueda por voz en este menú.
- Dock flotante de escritorio: superficie de cristal, bordes, iconos con mayor presencia y ampliación al pasar el cursor; conserva los accesos configurados. La causa exacta del deterioro visual anterior no se ha aislado.
- Apariencia: vista previa del tema actual, controles de modo y colores refinados. Conserva los 16 temas, personalización de fondos, iconos, mensajes y navegación.
- Mi perfil: integra preferencias regionales y recuperación de datos en desplegables; se retiran sus entradas independientes del menú de Ajustes. Se conservan las acciones de respaldo y las rutas anteriores.
- Membresías: selección clara de siete planes, un botón principal para continuar al panel de pedidos con el plan destacado. Se conservan los precios, enlaces de Mercado Pago, Soles previstos, historial y detalles secundarios. No crea un pedido ni cobra al seleccionar un plan.
- Sin cambios de permisos comerciales, credenciales, configuración de IA o base de datos. Los cobros reales continúan desactivados por defecto y el acceso premium efectivo requiere completar y validar la integración.

## Verificación

- npm run check: correcto.
- npm test: 767 superadas, 0 fallos, 0 omitidas.
- Chromium aislado a 390 y 1440 px: siete planes y selección, perfil con región y respaldos integrados, vista previa de apariencia, menú móvil con filtro y navegación a Agenda. No incluye prueba real de pagos, Safari, Render ni comportamiento completo del Dock.
- El menú móvil se inspira en la referencia aprobada y conserva el logo y paleta originales; no es una copia exacta de la imagen conceptual.
