# Kundari 0.99.55 · Paquete 7 — Consolidación comercial (primera revisión)

Base: ZIP completo 0.99.50. Los números 0.99.51–0.99.55 son etapas previstas; esta entrega no certifica que todas estén terminadas.

## Cambios reales
- Kairumi Studio: cuotas mensuales de texto rápidas y avanzadas por nivel configurables mediante la ruta administrativa existente, con autenticación de fundadora, secreto y validación del servidor. Los valores iniciales siguen siendo 150/5, 1000/75 y 2500/200. El sistema conserva las reservas existentes y adopta los valores iniciales al leer registros antiguos sin cuotas explícitas. Cambiar Pro no concede acceso Pro ni habilita compras. El límite diario y global preexistente sigue aplicándose.
- Presupuesto: validación de estructura, fechas, estados y costos de las reservas persistidas; ante registros inválidos se rechazan nuevas solicitudes. Las solicitudes se serializan en una instancia. Los costos son estimaciones basadas en las tarifas configuradas, no facturas. Si el proveedor reporta un costo mayor a la reserva, se contabiliza el costo reportado y se impiden nuevas reservas cuando se agota el límite; no constituye garantía de que la factura no supere el presupuesto.
- Membresías: selección determinista de la vigencia confirmada activa más larga cuando hay varias vigencias superpuestas; se excluyen operaciones simuladas, pendientes y planes desconocidos. Al expirar se conserva el acceso local existente. No se crean cobros ni se cambian precios.
- Cuenta > Seguridad > Consultar privacidad: distingue tamaño JSON de la copia actual, total de revisiones y límite técnico de una solicitud de respaldo. No son cuotas comerciales de almacenamiento ni mediciones de facturación de Supabase.
- Diseño: formulario de cuotas adaptado a pantallas estrechas, control de IA con tamaño accesible y foco visible. Se utiliza el tema existente.
- Versión, caché, metadatos, novedades, documentación y pruebas actualizados. No se modifica el formato de las copias, el contenido de usuarios ni los recursos gráficos originales.

## Verificación realizada
- `npm run check`: aprobado.
- `npm test`: 880 aprobadas, 0 fallidas, 0 omitidas (875 anteriores y 5 nuevas). Los cinco fallos iniciales correspondían a literales de la versión previa en pruebas de caché y metadatos; se actualizaron los literales sin retirar sus comprobaciones.
- `python tests/consolidation9955_browser.py`: aprobado en Chromium, módulo real de Studio aislado, endpoint simulado. Verifica consulta, cambio de cuota, envío de configuración, limpieza del campo secreto y ausencia de desbordamiento horizontal a 390 px. Las capturas usan datos de ejemplo.
- Sin pruebas físicas de Apple, pruebas de carga con bibliotecas grandes, ni pruebas con proveedores externos o base de datos de producción. No se ha desplegado nada ni se han realizado cobros.

## Estado de lanzamiento
Esta entrega NO es una candidata certificada de App Store. Véase `deploy/REVISION-9955.md` para los bloqueos y pasos de validación. No se incorporan nuevas variables de entorno ni migraciones. Los pilotos anteriores permanecen sujetos a sus activaciones, tarifas y limitaciones documentadas. El puerto local sigue siendo 4173.
