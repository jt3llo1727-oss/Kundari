# Kundari 0.99.6 — Acceso seguro y consolidación

Actualización desde 0.99.5, sin migración de Supabase. No cambies la tabla ni borres las cuentas o apuntes. Se conservan los siete enlaces de Mercado Pago y las verificaciones del servidor.

## Cuenta de fundadora (prioridad)

En Render conserva `KUNDARI_FOUNDER_EMAIL` con el correo real de la fundadora, `KUNDARI_FOUNDER_SECRET` con su clave administrativa aleatoria de 32 a 512 caracteres, y las demás variables ya configuradas. Si cambiaste el correo a `pending`, restáuralo antes de registrar. No publiques ni compartas la clave.

1. Despliega esta actualización y verifica `/healthz` (release 0.99.6).
2. Abre Kundari. Si la beta solicita autenticación HTTP, utiliza el acceso de piloto existente (`kundari` + `KUNDARI_PILOT_PASSWORD`).
3. Elige Crear cuenta. En el registro, escribe el correo exacto de fundadora, el usuario `Kundari.ceo` y una contraseña de cuenta nueva y única. Abre «Registro exclusivo de fundadora» e introduce la clave administrativa de Render. Si aparece la pantalla de recuperación de sesión, dispone de «Crear cuenta de fundadora».
4. El servidor solo admite ese registro con correo, usuario y clave correctos; no sobrescribe una cuenta existente. El identificador canónico se normaliza en minúsculas, `kundari.ceo`; el inicio de sesión acepta ambas capitalizaciones. El secreto no se almacena en la fila de cuenta ni en el navegador de forma persistente.
5. Comprueba Mi perfil y Kundari Admin. La fundadora no requiere comprar una membresía. Si desactivaste Finanzas, vuelve a `KUNDARI_FINANCE_PILOT=1` tras comprobar el acceso (solo con los requisitos de cobros ya validados). Comprueba Kairumi con una pregunta breve; el modelo, facturación y cuota dependen de OpenAI y Render.

## Google y Apple (configuración externa pendiente)

Se permiten los endpoints de inicio y retorno OAuth en Render. Se exige estado ligado al navegador, nonce y comprobación criptográfica del token. Para vincular a una cuenta de contraseña existente, usa Mi perfil > Cuentas vinculadas, confirma la contraseña y completa el proveedor. No se fusionan cuentas automáticamente por correo. Se conserva el identificador y la información original. Para desvincular se requiere la contraseña y se revocan las demás sesiones. La beta conserva su protección HTTP; no es todavía un lanzamiento público.

- Google: crea un cliente OAuth de aplicación web; `KUNDARI_GOOGLE_CLIENT_ID`, `KUNDARI_GOOGLE_CLIENT_SECRET`; origen `https://kundari.onrender.com`; URI exacta `https://kundari.onrender.com/api/account/social/google/callback`.
- Apple: requiere cuenta de desarrollador, App ID y Services ID asociados, dominio y retorno configurados; `KUNDARI_APPLE_CLIENT_ID` (Services ID), `KUNDARI_APPLE_CLIENT_SECRET` (JWT firmado y vigente, no la clave .p8). URI exacta `https://kundari.onrender.com/api/account/social/apple/callback`.
- Los botones quedan deshabilitados si faltan credenciales. Pruebas con identidades firmadas ficticias, no con cuentas reales de Google o Apple. La vinculación requiere una cuenta de contraseña; la fusión de cuentas ya separadas no se admite. Prueba especialmente el retorno en Safari/iPhone y la renovación del secreto Apple.
- Documentación: https://developers.google.com/identity/protocols/oauth2/web-server y https://developer.apple.com/help/account/capabilities/configure-sign-in-with-apple-for-the-web

## Recuperación de acceso

Se agregó «¿Olvidaste tu contraseña o usuario?», con código de 20 minutos y un solo uso enviado al correo registrado. El código se almacena como hash, se revocan las sesiones al cambiar la contraseña y se mantiene el ID de cuenta. Envío mediante Resend, elegido para esta integración, aún sin configurar: `KUNDARI_RECOVERY_RESEND_KEY` y `KUNDARI_RECOVERY_FROM` (remitente de dominio verificado). Los correos se envían solo cuando el usuario los solicita. La recuperación de cuentas OAuth se realiza con el proveedor. Se verificó el flujo con transporte ficticio; falta validar el envío real y la verificación de correo en el alta normal. No se recomienda retirar la barrera de beta hasta completar la protección de registro y recuperación, revisar abuso y probar los proveedores.

## Interfaz

- Se elimina el botón de nube de la barra lateral, sin retirar sincronización de Ajustes.
- Tarjetas de membresía a todo el ancho, siete importes originales, selección legible, checkout directo conservado. Se mantienen las advertencias de pago único y revisión manual. La fundadora no ve el botón de compra.
- Apariencia: muestras ampliadas, iconos originales, tarjetas de modo, navegación, Dock, barra lateral y ajustes de tipografía/fondos/mensajes; las opciones del Dock siguen condicionadas a navegación inferior. No se sustituye la identidad original ni se cambia Invita y gana.

## Comprobaciones y límites

776 pruebas Node superadas; comprobación de sintaxis y navegador Chromium aislado con almacenamiento y respuestas simulados a 390 y 1440 px. No se verificó el servidor real ni Safari; no se enviaron correos, no se cobraron transacciones ni se realizaron operaciones administrativas reales. Los pagos mantienen la conciliación manual; no se implementó aún el webhook de Mercado Pago, recargas, retiros, ni todas las herramientas de IA de producción. La cuenta de fundadora se puede crear sin esas funciones externas. No retires la beta privada ni la protección de finanzas sin completar las verificaciones.
