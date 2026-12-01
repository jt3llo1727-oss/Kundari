# Kundari 0.57.3 · Estabilidad de cuentas

Base acumulativa: ZIP de 0.57.2 entregado por la usuaria. Sin nuevas funciones comerciales, sin migración destructiva, sin cambio de URL, de esquema de cuenta ni de nombres de bases IndexedDB. Se mantiene la separación de cuenta y espacio sin cuenta.

## Correcciones
- El inicio y cierre de sesión verifican el estado real del servidor antes de recargar. Si el navegador no devuelve la cookie válida, se muestra el error en lugar de reiniciar repetidamente. Se comprueba identidad y se conservan los cambios locales antes del cambio de espacio.
- Se recuerda únicamente si hubo una cuenta confirmada, no su correo ni credenciales. Si se pierde esa sesión o falla el servidor, se ofrece recuperación explícita antes de abrir otro espacio. No se reemplaza la biblioteca de la cuenta. El modo local puede abrirse de forma deliberada.
- El servidor de desarrollo local conserva sesiones durante su vigencia original (12 h), mediante hashes de tokens y comprobación de la cuenta/credencial original, en `sessions573.json` (permisos 0600) bajo el directorio privado de datos. El cierre de sesión, revocación y cambio de contraseña invalidan las sesiones correspondientes. No persiste la clave de fundadora. Esta persistencia es para una sola instancia de desarrollo, no para servidores de producción concurrentes. El piloto de producción mantiene el esquema anterior.
- Se conserva el directorio predeterminado `~/.kundari-data`, independiente del ZIP. La Terminal indica el directorio utilizado y si se configuraron las variables administrativas, sin imprimir credenciales. Los permisos de fundadora siguen exigiendo el correo autorizado y la clave privada. Las variables de entorno de una Terminal nueva deben reconfigurarse con los valores originales.
- El service worker cambia de versión y conserva el mecanismo de actualización explícita. No se solicita borrar almacenamiento del navegador.

## Instalación
1. Conserva 0.57.2 y el respaldo privado ya realizado. Detén el servidor anterior con Control+C y cierra sus pestañas. No borres datos de Safari.
2. Descomprime el ZIP, entra en su carpeta con Terminal. Ejecuta `npm i` y `npm run lector:instalar` si necesitas el lector PDF.
3. Ejecuta `export KUNDARI_DATA_DIR="$HOME/.kundari-data"` y `npm run start:ia:cel`. Usa la misma Terminal autorizada de fundadora. Si se necesita aislar el diagnóstico de la IA, `npm start` también abre la app local en el puerto habitual.
4. Escribe manualmente http://127.0.0.1:4173/ en el mismo perfil de Safari utilizado antes (no localhost ni IP Wi-Fi). Si aparece Actualización disponible · Aplicar, actívala. Comprueba 0.57.3 en Acerca de. Inicia sesión con tu contraseña original; no registres una segunda cuenta. Si aparece onboarding, verifica si se trata de un espacio distinto: no implica pérdida automática. Los respaldos del servidor no se restauran automáticamente.
5. En Gestión de cuentas comprueba Sesión iniciada. En Kundari Admin utiliza la clave privada original. Si no aparece el panel, verifica las variables de la Terminal, no generes otra clave. Si hay un error, anota el texto exacto sin compartir credenciales.

## Pruebas y límites
- 706 pruebas Node superadas; 0 fallos. Tres pruebas nuevas cubren confirmación de sesión, marcador local sin identidad y recuperación de cuenta de fundadora existente tras recrear la instancia, revocación, vencimiento y cambio de contraseña. Se actualizaron tres expectativas del número de versión del caché.
- `npm run check` correcto; sintaxis del módulo nuevo también comprobada.
- Prueba de interfaz anterior de Cuenta y sincronización y Fundadora superada en Chromium con transporte y almacenamiento simulados. La prueba de navegación real de Chromium quedó bloqueada por la política del entorno (ERR_BLOCKED_BY_ADMINISTRATOR). No se ha probado Safari real ni los archivos privados de la Mac. No se afirma haber recuperado la cuenta real de la usuaria. La primera sesión de 0.57.2 estaba solo en memoria y puede exigir iniciar sesión una vez.
- El error de origen al abrir la API directamente desde una web externa puede ser el control de origen existente; no demuestra que los datos se hayan borrado. No se debilitó este control ni la separación entre cuentas.
- Pendiente: persistencia segura de la configuración de fundadora y servicios, confirmación en Safari, respaldo/recuperación real y revisión de producción. No se activan pagos reales.
