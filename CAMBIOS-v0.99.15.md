# Kundari 0.99.15 — Actualizaciones y compañero personalizado

Base: 0.99.14 (publicada en GitHub en el commit 7184b08; el parche fue reconstruido sobre los parches anteriores disponibles). No requiere instalar 0.99.13 ni modificar Supabase o las variables de Render.

## Actualizaciones
- El nuevo Service Worker solicita activación sin depender de que se descarguen todos los recursos ni de que se cierren todas las pestañas. No fuerza una recarga de la interfaz durante la activación.
- La navegación de entrada en línea utiliza el documento del servidor. La caché queda como alternativa cuando falla la red.
- Las rutas de JavaScript y CSS llevan la versión; los imports relativos heredan esa ruta. El servidor rechaza rutas de código de una versión distinta de la publicada, en lugar de entregar silenciosamente código de otra versión.
- El cliente comprueba release.json al abrir, recuperar el foco, recuperar conexión y periódicamente. La recarga automática se difiere si se está editando, grabando, estudiando, utilizando el chat, o hay otros estados protegidos. Antes de recargar, guarda el espacio local y comprueba de nuevo el estado. Se limita la repetición de intentos por versión.
- Se conserva la caché de versiones previas para las pestañas abiertas. La preparación de la caché sin conexión no bloquea la instalación; una descarga incompleta del núcleo no sustituye el documento de respaldo. La caché nueva se prepara después de abrir la app.
- Ruta excepcional /actualizar: entrega el documento actualizado sin pasar por la navegación de inicio que interceptaban los workers anteriores. Conserva el mismo origen, sesión y datos locales; vuelve a la dirección normal tras iniciar. No es necesario borrar los datos del sitio.

## Compañero
- El nombre de la mascota (profile.petName) es la identidad del chat y la bienvenida; Kiremi es el valor predeterminado si no hay nombre.
- Se elimina la petición redundante de personalizar la conversación de la bienvenida y el campo duplicado de nombre del compañero. En Mi perfil solo permanece el nombre preferido del usuario y su consentimiento de uso.
- El nombre del compañero se cambia en Mi pequeño mundo. Se mantienen el historial y las preferencias existentes.

## Verificación
- npm run check: correcto.
- npm test: 811 de 812 pruebas correctas. Las tres pruebas nuevas pasan; también pasan las simulaciones del Service Worker y sus pruebas de compatibilidad. La prueba de comparación de seis iconos sigue fallando con los recursos gráficos históricos recuperados para este entorno, igual que en las versiones previas. No se incluyen cambios de imágenes en el parche.
- La ruta /actualizar, los recursos versionados y el rechazo de versiones incorrectas se probaron por HTTP local. No se pudo completar una prueba de navegador Chromium real porque el entorno bloqueó la navegación local (ERR_BLOCKED_BY_ADMINISTRATOR). Falta verificar Safari/iPhone y la transición real desde una sesión 0.99.12 en Render. No se garantiza que un worker antiguo que nunca comprueba actualizaciones se reemplace de inmediato; para ese caso está la ruta de recuperación.
- No se limpian IndexedDB, localStorage ni cookies. No se cambian los precios ni las cuentas.
