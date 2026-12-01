# Kundari 0.57.4 · Sesión, recuperación y caché

Base acumulativa: Kundari-v0.57.3.zip. Se conservan puerto, esquema de cuentas, directorio de datos y nombres de IndexedDB. No hay migración destructiva ni se activan pagos.

- El service worker no intercepta navegaciones a release.json, healthz, sw.js, archivos u otras rutas fuera de la pantalla principal. Las API no se almacenan en caché. Inicio conserva el modo sin conexión. La activación de una actualización vuelve a la raíz de la aplicación, en vez de recargar una ruta de diagnóstico.
- El perfil local y la sesión del servidor se distinguen explícitamente. El perfil, la barra lateral y Gestión de cuentas consultan el estado autenticado. Se muestra el alias confirmado, no se utiliza el alias local para conceder permisos. Kundari Admin sigue requiriendo la cuenta y clave privada autorizadas.
- Una sesión confirmada en el mismo espacio no requiere recargar la aplicación. Si cambia el espacio, primero se protege el guardado, se confirma la sesión y se navega deliberadamente a Inicio con un marcador de recuperación. El marcador no es una credencial. Si al iniciar no se puede confirmar la sesión, se solicita recuperación en vez de abrir silenciosamente el espacio sin cuenta. Se ignoran respuestas de sesión obsoletas durante una transición.
- Gestión de cuentas mantiene visibles las funciones de sesión aunque fallen las consultas de respaldos. Las acciones de copias quedan deshabilitadas si no se pudo consultar su estado. La nueva ventana incluye Diagnóstico de sesión: versión de servidor, estado de cookie/sesión, espacio, origen y autorización administrativa. No muestra tokens, claves ni contraseñas. El servidor comprueba que la cuenta y su credencial correspondan a la sesión; se conservan controles de origen y separación de cuentas.
- Ajustes de distribución y desplazamiento de la ventana de cuenta, con diseño adaptable.

## Instalación en Mac
1. Conserva las versiones anteriores y el respaldo privado de ~/.kundari-data. No borres datos de Safari. Cierra las pestañas de Kundari y detén el servidor anterior con Control+C.
2. Descomprime la versión nueva. Abre su carpeta en la misma Terminal donde configuraste la cuenta de fundadora.
3. Ejecuta `npm i`, `npm run lector:instalar` (lector PDF), `export KUNDARI_DATA_DIR="$HOME/.kundari-data"` y `npm run start:ia:cel`.
4. Abre http://127.0.0.1:4173/ en el mismo perfil de Safari. Si aparece Actualización disponible · Aplicar, pulsa el botón para activar el nuevo service worker; no borres el almacenamiento del sitio. Confirma 0.57.4 abajo a la izquierda. Si no aparece, vuelve a cargar Inicio y comprueba la notificación de actualización.
5. Entra a Gestión de cuentas; si la sesión está activa, debe verse el alias autenticado sin formulario de acceso. Si solicita recuperar el acceso, usa una sola vez las credenciales originales. Si el formulario vuelve a aparecer o falla, abre Diagnóstico de sesión y anota el estado, sin compartir credenciales. No crees otra cuenta. Si no aparece Kundari Admin, verifica que la Terminal conserva las variables originales de autorización.

## Pruebas y límites
- 709 pruebas Node superadas, incluidas tres nuevas: clasificación de estado y ámbito, rutas de caché, y flujo HTTP de la cuenta existente con sesión vigente, ausente o revocada, autorización de fundadora y rechazo de origen/ámbito incorrectos. `npm run check` correcto; módulo nuevo comprobado con `node --check`.
- Prueba de interfaz Chromium con transporte y almacenamiento simulados superada: pestañas, alias, diagnóstico, panel de fundadora, ocultación del formulario de clave, cabecera sin correo y diseño móvil. No equivale a comprobar cookies de Safari en un Mac real.
- El intento de navegación Chromium real en el entorno de pruebas quedó bloqueado por ERR_BLOCKED_BY_ADMINISTRATOR. No se ha podido reproducir directamente el bucle de la usuaria ni comprobar sus datos reales. La corrección de caché sí está demostrada por las pruebas. La recuperación de la sesión real queda pendiente de comprobar en Safari.
- Las variables administrativas siguen siendo de la sesión de Terminal. No se persisten secretos ni se modifican cuentas o apuntes de la usuaria. La prueba de integración con su Mac es requisito antes de avanzar a producción.
