# Kundari 0.99.4 — Inicio, Dock y administración de fundadora

Base: Kundari 0.99.3. No requiere nueva migración SQL si se aplicaron las migraciones de 0.99.0. Mantiene datos, funciones y personalizaciones existentes.

- Inicio: se retira el límite de ancho, se ajusta su título y se conserva el orden de widgets. El fondo personalizado se aplica al espacio de trabajo de toda Kundari por defecto; en el diálogo Fondo de mi espacio se puede elegir Solo Inicio. Las hojas conservan su propio estilo.
- Biblioteca: se elimina el botón de flecha; el icono abre el menú rápido al pasar el cursor. Clic normal abre Biblioteca; pulsación larga táctil y flechas del teclado permiten abrir el menú. Se mantiene Escape para cerrar.
- Fundadora: `Kundari.ceo` es alias reservado del correo configurado en el servidor. Usa la contraseña de la cuenta existente. No se crea una cuenta ni se otorgan permisos al nombre de usuario por sí solo. La administración remota exige sesión vigente, ámbito de cuenta correcto y clave administrativa privada. Se consultan métricas agregadas sin leer apuntes de terceros. El registro de gastos remoto permanece en el módulo financiero; no se habilitan las antiguas operaciones locales.
- Acceso: se implementa un piloto optativo para que la prueba gratuita de tres días y las vigencias reales confirmadas permitan usar la IA de texto en la nube. La fundadora tiene acceso sin comprar una membresía; los límites del piloto siguen aplicando (5 consultas por cuenta y 20 globales al día). Las simulaciones, pedidos pendientes y vigencias expiradas no conceden acceso. Los apuntes no se bloquean. No hay cobros automáticos ni recargas reales de Soles.
- Mercado Pago: permanecen los siete enlaces originales. En Render el modo `mp-review` requiere configuración de IA y activación explícita del piloto de acceso. La conciliación sigue siendo manual. No activar pagos antes de validar la recepción, identidad del comprador, importes, prueba gratuita y acceso efectivo en el entorno real. La identificación comercial, devoluciones, costos de Soles, auditoría y lanzamiento público siguen pendientes.

## Configuración de Render

Mantén el entorno actual y la beta privada. No compartas secretos en chat ni los subas a GitHub.

1. Verifica `KUNDARI_CLOUD_MODE=account-pilot` y el almacenamiento Supabase existente. La cuenta de fundadora debe existir ya con correo y contraseña.
2. Define `KUNDARI_FOUNDER_EMAIL` con el correo exacto de esa cuenta y `KUNDARI_FOUNDER_SECRET` con la clave privada existente de al menos 32 caracteres (o una nueva aleatoria). No reutilices la contraseña de inicio de sesión. Guarda y comprueba el acceso de fundadora y el alias `Kundari.ceo`.
3. Para finanzas de prueba, `KUNDARI_FINANCE_PILOT=1` y `KUNDARI_PAYMENT_MODE=simulation`. No genera cobros. Para Comunidad, `KUNDARI_COMMUNITY_PILOT=1` habilita el piloto existente.
4. Para la IA en nube, requiere `KAIRUMI_CLOUD_AI=openai-pilot`, `OPENAI_API_KEY` y `KAIRUMI_CLOUD_MODEL` (un modelo compatible habilitado en tu cuenta API). La cuenta API necesita presupuesto disponible; la suscripción a ChatGPT no sustituye el acceso API. Comprueba una consulta real y los límites de consumo. No activa voz, visión ni navegación avanzada.
5. No activar `mp-review` hasta verificar los siete enlaces, la recepción y el acceso. El servidor exige `KUNDARI_MP_LINKS_VERIFIED=1` y `KUNDARI_MP_ACCESS_PILOT=1` además de IA configurada, cuenta de fundadora y clave privada. El modo sigue siendo piloto supervisado, no un sistema comercial completo.

## Validación

770/770 pruebas automatizadas, sin fallos; comprobación de sintaxis. Prueba HTTP de fundadora remota y prueba de acceso y caducidad con Supabase y proveedor de IA simulados. Prueba Chromium aislada a 390 y 1440 px: ancho de Inicio, fondo compartido y Solo Inicio, menú Biblioteca por hover y teclado y navegación normal. No se probó pulsación larga en un dispositivo físico ni Safari, el proveedor de IA real, cobros reales ni Render real. No se han modificado variables del servidor de la usuaria ni activado pagos o servicios externos desde este entorno.
