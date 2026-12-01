# Kundari 0.56.6 — Paquete 23

## Membresías y pagos de prueba
- Ajustes → Planes y pagos → Membresías de prueba → Abrir entorno de prueba. Requiere una cuenta local.
- Registro de prueba gratuita de 3 días, una vez por cuenta, almacenado en el servidor. No habilita ni restringe funciones reales.
- Checkout alojado de Stripe, exclusivamente con clave `sk_test_...` configurada en el servidor. Tarjetas de prueba únicamente. Los siete planes de pago son pases de duración fija, sin renovación automática.
- Importe MXN en centavos calculado en el servidor. Identidad del pedido, sesión de Stripe, importe, moneda, modo de prueba y estado de pago verificados antes de registrar un acceso de demostración. Verificar de nuevo no amplía el acceso.
- Pedidos separados por cuenta y persistentes en `billing-test566.json` fuera de public. No almacena números de tarjeta.
- Los códigos promocionales existentes siguen disponibles e independientes. Los pedidos de prueba no se cuentan como ingresos, no se mezclan con promociones ni autorizan funciones pagadas.

## Probar en tu Mac
Detén la versión anterior y abre la carpeta nueva. `npm i` y `npm run start:ia:cel` funcionan como antes. Sin clave, puedes probar el registro gratuito. Para habilitar checkout de prueba, obtén una clave secreta de prueba desde tu panel Stripe, sin compartirla en el chat ni ponerla en el código. En Terminal zsh:

```sh
read -s 'KUNDARI_STRIPE_TEST_KEY?Clave de prueba de Stripe: '
echo
export KUNDARI_STRIPE_TEST_KEY
npm run start:ia:cel
```

En Planes y pagos abre el entorno de prueba y selecciona un pase. Stripe abrirá su página alojada. Usa solamente datos de prueba documentados por Stripe. Al regresar, abre otra vez el panel y pulsa Verificar. El retorno por sí solo no confirma un pago. Si dejaste un pedido abierto, usa Continuar; si caducó, vuelve a crear uno. Cierra el servidor y elimina la variable con `unset KUNDARI_STRIPE_TEST_KEY` al terminar.

Referencias: https://docs.stripe.com/api/checkout/sessions/create · https://docs.stripe.com/api/checkout/sessions/retrieve · https://docs.stripe.com/testing · https://docs.stripe.com/keys

## Límites
No acepta claves live. No hay cargos reales, suscripciones recurrentes, facturación, impuestos, devoluciones ni webhooks. SPEI, OXXO y otras opciones no están conectadas. Las rutas de pago no se habilitan en el piloto móvil ni producción. No se ha probado el proveedor externo con credenciales reales de prueba; la comprobación del flujo HTTP usa respuestas simuladas de Stripe. Los datos de prueba no deben migrarse a un libro contable real. Antes de producción: decidir renovaciones y condiciones, validar costos, configurar webhooks autenticados e idempotentes, reconciliación/reembolsos, protección multiusuario, obligaciones fiscales y condiciones comerciales. No registrar pagos fuera del sistema como si estuvieran verificados por Stripe.

## Verificación
685/685 pruebas automáticas y comprobación de sintaxis correctas; tres nuevas pruebas cubren precios, rechazo de sesiones inválidas, autorización, persistencia e idempotencia. No se ha realizado una prueba visual nueva de este panel.
