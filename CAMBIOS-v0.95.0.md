# Kundari v0.95.0 — Finanzas y SPEI

Actualización incremental desde 0.92.0. Conserva temas, organización, apuntes, Comunidad y preferencias regionales.

- Nuevo registro de pedidos, separado de las pruebas anteriores. Precios de membresías en MXN tomados del catálogo del servidor, referencia individual, historial por cuenta, estados y vigencias calculadas en servidor. La renovación anticipada se agrega al final de la vigencia registrada; no hay cargo automático. La interfaz muestra por separado vigencias reales registradas y simuladas.
- SPEI: simulación por defecto en desarrollo local; desactivado por defecto en Render. Se prepara un modo manual opcional para una futura prueba supervisada, con CLABE de 18 dígitos y dígito de control válido, banco y titular configurados únicamente en el servidor. No se confirma titularidad con el algoritmo de CLABE; debe verificarse fuera de Kundari. El modo manual requiere confirmación explícita de verificación y autorización administrativa. La CLABE, si se configura, solo se muestra al usuario autenticado con un pedido manual pendiente correspondiente a esa cuenta receptora. No se incluyen datos bancarios reales en esta entrega. No activar todavía el modo manual: no hay control comercial de acceso a las funciones pagadas ni conciliación bancaria real, política de devoluciones o auditoría externa.
- Administración: revisar simulaciones; el flujo manual preparado exige confirmación de abono, importe exacto y clave de rastreo única. La clave se guarda como huella SHA-256, no como texto; el pedido no se acredita dos veces. Si cambia la cuenta receptora se bloquea la confirmación de los pedidos anteriores. Solo hay un pedido real pendiente por cuenta. Los pedidos reales no admiten cancelación/rechazo automático: las incidencias y devoluciones requieren un proceso de conciliación aún pendiente.
- Finanzas: totales registrados, del día y del mes (fecha de conciliación en zona Ciudad de México), gastos manuales por mes y categoría, resultado mensual estimado antes de impuestos/devoluciones, y exportación JSON. No es estado bancario ni contabilidad fiscal. Las simulaciones no suman ingresos reales. Los gastos manuales de este módulo son independientes de los del panel anterior, sin migración automática ni cálculo de costos de IA.
- Soles: ejemplo de prueba de 100 Soles por $29 MXN, exclusivamente simulado, no precio comercial aprobado. No se compran Soles reales ni se consumen los simulados. El acceso comercial, saldo consumible, recompensas y reparto a creadores quedan pendientes.
- Persistencia: registro finance950.json, separado de Comunidad, usando el almacenamiento privado existente. En Render se mantiene el modelo de una instancia y beta privada de hasta diez cuentas; necesita una migración de lista permitida. No se habilitan otros endpoints de administración antiguos en Render.

## Validación

764/764 pruebas Node; npm run check aprobado. Cinco nuevas pruebas cubren configuración, precios, aislamiento, vigencia y renovación, simulaciones, conciliación con datos ficticios, duplicados, gastos y persistencia; incluida una prueba HTTP de Render con Supabase simulado. No se probó una cuenta bancaria, Supabase real, ni se realizó despliegue o auditoría externa. La vigencia es un registro en servidor, no un mecanismo efectivo de autorización de funciones premium. Todavía no está listo para aceptar dinero real.

## Actualización desde 0.92.0

```sh
git apply --check Kundari-v0.95.0.patch.txt && git apply Kundari-v0.95.0.patch.txt && git status --short
npm test
npm run check
```

Para probar en Render: primero ejecutar deploy/supabase950.sql en el SQL Editor de Supabase (preserva datos y RLS). Mantener KUNDARI_CLOUD_MODE=account-pilot, una sola instancia y contraseña de beta privada. Con la cuenta administrativa de contraseña ya creada y verificada por la propietaria, configurar variables privadas en Render: KUNDARI_FINANCE_PILOT=1, KUNDARI_SPEI_MODE=simulation, KUNDARI_FOUNDER_EMAIL (correo de la cuenta existente), KUNDARI_FOUNDER_SECRET (clave privada aleatoria de 32–512 caracteres). No compartir secretos ni guardar datos bancarios en el repositorio. No habilitar modo manual hasta cerrar los requisitos descritos arriba. La configuración no realiza una conexión con Banco Plata. El acceso a Finanzas se muestra en Mi cuenta para la fundadora y el servidor exige además su clave administrativa.
