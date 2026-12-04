# Kundari 0.99.31 · Activar la sincronización definitiva

## Despliegue
1. En el proyecto Supabase que ya usa Kundari, abre SQL Editor > New query. Ejecuta `deploy/supabase9931.sql`. Es una migración aditiva: no toca las filas de cuentas, sesiones o copias existentes, y mantiene las partes privadas mediante RLS. No crea otro proyecto ni exige una clave nueva.
2. Publica el código 0.99.31 en la rama principal de tu repositorio actual.
3. En el servicio Render actual, entra en Environment y agrega `KUNDARI_LARGE_SYNC=1`. Conserva las otras variables (incluida `KUNDARI_SNAPSHOT_LIMIT_MIB`). Guarda y despliega la nueva versión. El límite de las solicitudes de copia sube a 64 MiB; el límite antiguo sigue aplicando a las demás rutas.
4. Abre Kundari en la Mac y el teléfono (misma cuenta). Actualiza desde `/actualizar` si todavía aparece 0.99.30. La combinación se ejecuta al abrir la aplicación y en Inicio cuando llegan cambios. En Ajustes > Cuenta y sincronización > Sincronizar ahora puedes iniciarla explícitamente. No selecciones Enviar copia local ni Recuperar copia para resolver conflictos.
5. Comprueba que los apuntes antes ausentes están en ambos dispositivos y que sus imágenes abren. No borres los datos de sitio ni cierres sesión durante la comprobación.

## Qué cambia
- Combina registros distintos por identificador; usa un ancestro común verificado si sigue en el historial. En ausencia de ancestro, una ausencia no se interpreta como borrado.
- Cuando dos versiones del mismo apunte tienen contenido diferente, conserva la versión remota en el identificador original y la local en una copia de sincronización. No mezcla arbitrariamente HTML ni dibujos. Un conflicto de contenido binario con el mismo identificador se detiene de forma conservadora. Los cambios no compatibles en campos de preferencias se resuelven a favor del dispositivo local y las versiones originales quedan en la copia de recuperación local y el historial remoto si hay espacio.
- Escritura remota condicionada a la revisión verificada; si otro dispositivo modifica el servidor, la escritura falla y se reintenta. IndexedDB protege la revisión local y guarda una copia de recuperación en la misma transacción. No se recarga automáticamente el editor mientras estás escribiendo; los cambios remotos se recuperan al volver a Inicio o al pulsar Sincronizar ahora.
- Almacenamiento por partes comprimidas, verificadas con SHA-256. El manifiesto de una generación se publica al terminar de guardar sus partes. Si falla la escritura de una parte, la generación anterior sigue activa. La tabla nueva almacena las partes; las copias antiguas siguen siendo legibles y se migran en la próxima escritura. Historial acotado a 80 MiB en total y hasta dos revisiones anteriores (pueden ser menos por tamaño); se retiene además la generación anterior para lectores en tránsito.
- La cuota de 64 MiB se mide en JSON UTF-8, no en tamaño del HTML antes de importarlo. El límite sigue existiendo para evitar agotar memoria del servidor; si se supera, se muestra un aviso sin reemplazar datos. El almacenamiento contratado de Supabase/Render también puede limitar el servicio.

## Importante
Mantén `KUNDARI_LARGE_SYNC=1` y la tabla una vez que haya copias en el nuevo formato. Una versión anterior no sabe leer el manifiesto de partes. No desactives la variable ni vuelvas a desplegar 0.99.30 sin convertir las copias de forma controlada. Las copias privadas no tienen cifrado extremo a extremo. La arquitectura del piloto presupone una única instancia de Render para las escrituras serializadas.

Las pruebas locales no sustituyen la comprobación con los dispositivos y el servicio real. No se ha modificado ningún dato de tu cuenta en producción desde esta entrega.
