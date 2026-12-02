# Kundari v0.80.0 — Membresías y guía interactiva

Base: v0.70.0. Actualización acumulativa de preparación de beta privada.

## Cambios
- Guía contextual sobre la interfaz existente con oscurecimiento, progreso por módulo, pausa, reanudación y omisión. Nuevos pasos de Inicio, fondos, widgets, Kairumi, Kiremi, Soles, membresía y sincronización. Se actualizan también los tutoriales del centro de ayuda. No se reemplazan las notas de bienvenida existentes que pudieran haber sido editadas por el usuario.
- Mi perfil → Mi membresía: calculadora de Soles con la tarifa ilustrativa existente y explicación de costos. No se hacen llamadas de IA desde la calculadora.
- Panel de pedidos Stripe de prueba: resumen de vigencia, pedidos programados y pendientes a partir de las respuestas del servidor. No concede acceso comercial ni cobra dinero.
- Se conservan precios de referencia (MXN): prueba de tres días, diario 29, semanal 69, quincenal 99, mensual 149, trimestral 399, semestral 699, anual 1199.
- Nueva versión de caché offline; no cambia el almacenamiento de cuentas ni el esquema de Supabase.

## Validación
- 750 pruebas Node automatizadas, más la comprobación de sintaxis npm run check.
- Prueba de navegador Chromium aislado con almacenamiento y red simulados: guía en 390/1440 px, pausa y reanudación del mismo paso, omisión, cálculo de Soles sin cargos. No sustituye pruebas reales en Safari, Stripe, Supabase o Render.

## Actualización
Desde una copia limpia de v0.70.0, subir Kundari-v0.80.0.patch.txt y ejecutar:

```sh
git apply --check Kundari-v0.80.0.patch.txt && git apply Kundari-v0.80.0.patch.txt && git status --short
npm test
npm run check
```

Revisar los cambios antes de confirmar y publicar. No se necesita migración adicional de Supabase para esta actualización. Mantener respaldos de los datos existentes. El entorno Render conserva sus restricciones de piloto y la integración Stripe de prueba no se activa allí por esta versión.

## Pendientes antes de comercializar
Facturación y autorización de membresías reales en servidor, webhooks verificados e idempotencia, saldo y libro de movimientos de Soles, reconciliación, reembolsos, renovaciones, reglas de impuestos, políticas de privacidad y de tiendas, auditoría de seguridad, pruebas reales de sincronización e IA. No habilitar cobros hasta validar estos aspectos. El recorrido se presenta por módulo; no obliga a crear apuntes ni a repetir la bienvenida ya completada. La cobertura visual automatizada actual se limita a Inicio y el estimador, no a cada paso de cada módulo.
