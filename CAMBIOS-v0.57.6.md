# KUNDARI · v0.57.6
**Tu mente, tus reglas.** · Beta privada · 1 de diciembre de 2026

Actualización acumulativa sobre la v0.57.5. Conserva la tabla `public.kundari_pilot575`, el repositorio existente, la cuenta de prueba, la protección HTTP Basic del piloto y el mismo servicio Render. No contiene las credenciales de Render o Supabase. No se requiere modificar el esquema SQL.

## Cambios de funcionamiento
- Las copias nuevas usan SHA-256 sobre una representación JSON determinista (`canonical-v1`); PostgreSQL JSONB puede reorganizar las propiedades sin invalidar el contenido. Las listas conservan su orden. No se ignoran huellas incorrectas ni se certifican respaldos antiguos que no pasan su comprobación.
- Los respaldos antiguos con huella sensible al orden se muestran como «Copia antigua sin verificación». Se conserva el registro y se bloquea su recuperación directa. Desde la Mac con los datos correctos, la usuaria puede enviar expresamente una nueva copia; la anterior se conserva en el historial dentro de los límites de retención (dos anteriores y cuota). No se borra ni se vuelve a firmar silenciosamente un respaldo antiguo.
- En el piloto Render con sesión confirmada se programa la subida de una copia después del guardado local, con un retraso de 2,5 segundos y revisión de la base común. Solo se envía automáticamente si no existe copia remota o si la revisión remota sigue siendo la misma que la última sincronizada. Si existen cambios diferentes o una copia antigua, no se sobreescribe nada automáticamente. El servidor exige la revisión esperada para cada escritura.
- Se intenta recuperar automáticamente una copia verificada al abrir por primera vez un espacio de cuenta en un dispositivo sin datos locales. También al abrir nuevamente un espacio cuya copia local coincide con la última base común y cuya revisión remota ha cambiado. En una sesión ya abierta, los cambios remotos se indican para revisión; no se mezclan ni se aplican de manera automática mientras se escribe. La sincronización no equivale todavía a colaboración en tiempo real.
- Indicador de guardado local, pendiente, nube, desconexión, conflicto, error y límite. El límite actual del piloto continúa siendo 1 MiB por solicitud, incluidos archivos y audio. Sincronización de preferencias incluidas en el respaldo; historial de Kairumi aparte y local. El código no activa servicios de pago.

## Correcciones de interfaz
- El nombre Mi biblioteca abre la biblioteca directamente; una flecha independiente despliega el árbol rápido.
- La portada de cuaderno en estilo de etiqueta clásica ajusta tipografía y ancho; el encabezado de Notebook Studio queda fuera del área desplazable. Se conserva la estética y las portadas existentes.
- El cuaderno nuevo conserva su nombre propio; su primer apunte se titula Sin título, con edición independiente.
- Enter en el título coloca la selección al comienzo del cuerpo del apunte. Ajustes de distribución de herramientas con etiquetas e iconos para evitar anchuras fijas incompatibles con sus textos.
- Estado de guardado visible en cabecera del editor y acceso directo a Cuenta y sincronización en el perfil/barra lateral. Botón Cerrar sesión al final del perfil con aviso de sincronización pendiente.
- Ajustes de interfaz de registro y acceso. Mínimo de 8 caracteres en cuentas de estudiante (recomendados 12 o más), coherente entre servidor y formulario. La contraseña aleatoria de la beta permanece con mínimo 24 caracteres. No se activan proveedores sociales, pagos, recuperación de contraseña por correo ni acceso administrativo en el piloto Render.
- Guía interactiva revisada con biblioteca, edición, agenda, cuenta y estado de guardado; se conserva la posibilidad de omitirla. El onboarding completado se recupera junto al espacio sincronizado cuando existe copia verificable.

## Validación y límites
- `npm run check`: comprobación de sintaxis correcta.
- `npm test`: 719 pruebas automatizadas aprobadas. Incluye prueba HTTP del piloto con almacenamiento simulado que reordena las claves como JSONB, registro con contraseña de ocho caracteres, lectura del respaldo nuevo después de reiniciar instancia, historial de copia antigua no verificable, rechazo de revisión obsoleta y aislamiento de cuenta.
- No se realizó un despliegue real en el servicio de la usuaria ni se probaron Safari de Mac/iPhone o Supabase real tras este cambio. El entorno bloqueó la navegación de Chromium a las direcciones de prueba. No se garantiza la corrección visual en todos los dispositivos hasta repetir la auditoría en la beta.
- Se mantiene un piloto de una sola instancia, máximo diez cuentas, sin IA ni cobros reales. Los respaldos no tienen cifrado de extremo a extremo. No se debe usar como único almacén de apuntes importantes ni para información clínica/personal hasta completar pruebas de persistencia, seguridad, recuperación y aislamiento. El límite de 1 MiB no permite archivos grandes; almacenamiento por archivo y fusión de cambios simultáneos quedan pendientes. Google/Apple, perfil de fundadora en Render y recuperación de acceso también quedan pendientes.

## Actualizar el servicio existente
1. En Codespaces, sube `Kundari-v0.57.6.zip` al repositorio de trabajo, sin confirmar el ZIP.
2. En la terminal situada en `/workspaces/Kundari`, ejecuta `unzip -n Kundari-v0.57.6.zip -d ~/kundari-import`.
3. Ejecuta `rsync -a --exclude=.git --exclude=.env --exclude=.kundari-data ~/kundari-import/Kundari-v0.57.6/ /workspaces/Kundari/` (no uses `--delete`).
4. Revisa `git status --short`, ejecuta `npm run check` y `npm test`. Confirma solo los cambios esperados y revisa que no haya secretos o ZIP preparados. `git add .` seguido de `git diff --cached --stat` y `git diff --cached --name-only`.
5. Si la revisión es correcta: `git commit -m "Kundari v0.57.6 - sincronizacion segura" && git push origin main`.
6. En Render, en el servicio Kundari que ya existe, usa Manual Deploy → Deploy latest commit. No cambies las variables, el plan Free ni Supabase. Verifica `curl -sS https://kundari.onrender.com/healthz` (release 0.57.6).
7. En la Mac, abre la beta y usa el aviso «Actualización disponible · Aplicar» si aparece. Conserva el espacio local; no borres datos del navegador. Comprueba versión 0.57.6. Si aparece «Copia antigua sin verificación», entra a Cuenta y sincronización → Copias y almacenamiento → Enviar copia local desde la Mac que contiene el apunte; confirma solo si el contenido local es el correcto. No envíes la copia vacía del iPhone.
8. Comprueba «Guardado en la nube» y la nueva revisión. En iPhone, actualiza la versión e inicia sesión con la misma cuenta. Si el espacio local ya fue inicializado y es distinto, usa Copias y almacenamiento → Comparar con mis datos y Recuperar copia, únicamente si deseas sustituir el espacio de prueba vacío. No sobrescribas contenido importante. Verifica luego edición, reinicio y recuperación.
