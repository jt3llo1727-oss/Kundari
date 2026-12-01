# Kundari 0.53.4

Actualización acumulativa de 0.53.3. Conserva los datos, el puerto 4173, el editor y las colecciones originales.

- Selector de 16 colores desde la entrada, con vista inmediata del panel del logotipo y guardado local de la elección sin vaciar el formulario.
- Barra lateral y recuadro redondeado superior con el color elegido. El área de trabajo permanece neutra. Botones e iconos con contraste calculado, y Carbón usa su tono oscuro real.
- Inicio con Apple y Google: formulario y rutas de autorización en servidor, solo habilitadas cuando el administrador configura las credenciales y un origen HTTPS. Sin credenciales, los botones se muestran desactivados y explican el motivo. No se simula un inicio de sesión.
- Los proveedores crean identidades de servidor independientes, identificadas por proveedor y subject firmado, no por correo. No se fusionan cuentas existentes automáticamente. Vincular/desvincular cuentas y sincronizar automáticamente siguen pendientes. Los apuntes locales continúan compartiendo el almacenamiento del perfil de navegador, como en la versión anterior; utilizar perfiles de navegador separados en dispositivos compartidos.

## Activación de acceso externo (administrador)

Configurar el proxy HTTPS hacia el servidor de loopback (127.0.0.1:4173) preservando el Host público y sin exponer directamente el servidor. Definir las variables exclusivamente en el entorno del servidor, nunca en public ni en el ZIP:

```
KUNDARI_PUBLIC_ORIGIN=https://tu-dominio
KUNDARI_GOOGLE_CLIENT_ID=...
KUNDARI_GOOGLE_CLIENT_SECRET=...
KUNDARI_APPLE_CLIENT_ID=...
KUNDARI_APPLE_CLIENT_SECRET=...
```

Registrar los callbacks exactos en los paneles de desarrollador:
- Google: `https://tu-dominio/api/account/social/google/callback`
- Apple: `https://tu-dominio/api/account/social/apple/callback`

El identificador Apple es el Services ID y su secreto es el JWT de cliente generado con la clave privada autorizada de Apple (debe rotarse antes de expirar). Configurar también los dominios y permisos correspondientes. El servidor verifica las firmas RS256, emisor, audiencia, expiración, nonce y correo verificado; usa estado de un solo uso vinculado al navegador y PKCE en Google. No almacena tokens de acceso ni secretos en el navegador. La integración requiere pruebas con cuentas reales y revisión de seguridad antes de producción. No se ha desplegado el sitio público.

Referencias oficiales: https://developers.google.com/identity/openid-connect/openid-connect y https://developer.apple.com/documentation/signinwithapple/verifying-a-user .

## Pruebas

`npm run check`, `npm test` (589 pruebas, incluidos flujos de proveedor con respuestas simuladas y firma real de prueba). `python tests/appearance534_ui.py` (Chromium aislado, almacenamiento simulado, 16 colores × 2 modos × 2 tamaños de pantalla). No se probaron credenciales reales, Safari o dispositivos físicos.
