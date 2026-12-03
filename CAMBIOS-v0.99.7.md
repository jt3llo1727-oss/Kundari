# Kundari 0.99.7 — Perfil de fundadora y cuenta

Parche desde 0.99.6. No requiere migración de Supabase ni nuevas variables en Render. Conserva la configuración actual y los datos existentes.

- Inicio de sesión y registro normales: sin botones Google/Apple ni campos de fundadora. Se conservan internamente los endpoints OAuth para futura activación; no configures los proveedores por ahora.
- Alta inicial de fundadora: `https://kundari.onrender.com/?fundadora=1` (solo sin sesión). La dirección no es un control de seguridad: se exige la autenticación HTTP del piloto y el servidor verifica el correo configurado, el usuario reservado y la clave administrativa privada. No incluyas ningún secreto en la URL. Una vez registrada, usa el acceso normal con `Kundari.ceo` y su contraseña personal. No crees otra cuenta si ya existe.
- Mi perfil: muestra Kundari, @Kundari.ceo, CEO y fundadora y el logo original de la aplicación cuando la sesión de servidor confirma el rol. Kundari Administración solo se enlaza desde Mi perfil. El panel sigue exigiendo la clave privada para las operaciones administrativas; no se elimina esa comprobación.
- Cuenta y sincronización: secciones integradas, botones compactos, iconos con dimensiones explícitas, estados y tarjetas legibles. Se conservan las acciones de seguridad y respaldos.
- Sin cambios a Mercado Pago, los precios, los apuntes o la estructura de almacenamiento. Sigue siendo un piloto con conciliación manual. La IA y la recuperación de cuentas requieren comprobar los servicios externos; no se han activado desde este paquete. Se conserva la barrera HTTP del piloto.

Instalación: descomprime con `unzip -o Kundari-actualizacion-0997.zip`, aplica `git apply --check actualizar-0997.patch && git apply actualizar-0997.patch`, verifica `node -p "require('./package.json').version"`, ejecuta `npm test`, `git add -u && git add CAMBIOS-v0.99.7.md tests/refinement997_isolated.py`, `git commit -m "Kundari v0.99.7"`, `git push origin main`. Despliega en Render y comprueba `/healthz`. No publiques ZIP, parches ni secretos.

Pruebas: 776 pruebas Node, sintaxis y navegador Chromium aislado (390 y 1440 px, cuenta simulada), sin probar Safari ni credenciales o transacciones reales. No se modifica el servidor remoto.
