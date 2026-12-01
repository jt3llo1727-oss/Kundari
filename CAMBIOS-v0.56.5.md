# Kundari v0.56.5 · Paquete 22

## Centro de control de fundadora (piloto local)
- Conserva la autorización doble: sesión de la cuenta de correo configurada y clave privada de fundadora. No usa el rol del perfil local para otorgar permisos. El servidor de producción y el acceso móvil mantienen las restricciones del paquete anterior.
- Métricas agregadas de archivos de cuentas, sesiones vigentes en memoria, cuentas con respaldos y bytes de archivos de respaldos (incluyen revisiones). No lista identidades de terceros ni lee sus apuntes. Las sesiones no sobreviven al reinicio.
- Catálogo de ocho planes vigentes en la demostración, con importes en MXN. No cambia precios, derechos ni activa pagos. Los ingresos y suscripciones reales siguen sin fuente.
- Conteo agregado de promociones existentes y beneficios vigentes, sin exponer códigos ni correos. No equivale a ingresos. La emisión de códigos conserva su autorización administrativa separada.
- Registro manual de gastos por mes y categoría, almacenado en `founder-expenses565.json` en el directorio privado del servidor. Alta/eliminación requieren de nuevo la clave y la eliminación requiere confirmación. Importes guardados en centavos enteros. No es un sistema fiscal ni contabiliza automáticamente costos del proveedor de IA. Límite de 1000 registros. No registra detalles de clientes.
- La clave no se persiste en el cliente. El límite de intentos del servidor local sigue aplicándose. El acceso público de administración permanece deshabilitado.

## Activación local (Mac, Terminal zsh)
1. Guarda una copia de tus apuntes y respalda el directorio privado de cuentas anterior. Para conservar las cuentas y gastos al cambiar de carpeta de versión, usa el mismo directorio absoluto `KUNDARI_DATA_DIR` previamente respaldado. No pongas datos privados dentro de `public`.
2. Detén la versión anterior. En el directorio nuevo ejecuta `npm i`.
3. Si no has configurado una clave de fundadora, genera una aleatoria con `openssl rand -hex 32` y guárdala en un gestor de contraseñas. No la envíes por chat ni la incluyas en archivos compartidos.
4. En la misma Terminal ejecuta (sustituye el correo por el de tu propia cuenta local):

```zsh
export KUNDARI_FOUNDER_EMAIL='tu-correo@example.com'
read -rs 'KUNDARI_FOUNDER_SECRET?Clave privada: '; echo
export KUNDARI_FOUNDER_SECRET
npm run start:ia:cel
```

5. Abre http://127.0.0.1:4173/ desde la Mac, inicia sesión con la cuenta de correo local autorizada y entra a tu perfil y a Perfil de fundadora. Si aún no existe, regístrala localmente primero con una contraseña propia. La clave de fundadora es distinta de la contraseña de cuenta. No publiques el servidor de desarrollo ni compartas credenciales.
6. Introduce la clave para consultar el panel. Vuelve a introducirla para actualizar estadísticas o modificar gastos. La interfaz muestra solamente los datos de esa instancia.

## Pruebas
- 682 pruebas automatizadas superadas, incluida autorización, validación de importes, persistencia del registro y eliminación confirmada en servidor HTTP de prueba.
- Interfaz aislada en Chromium con API simulada: alta, total mensual, limpieza del campo de clave y eliminación.
- Sintaxis y archivo ZIP comprobados. No se validó Safari físico, ni se conectaron proveedores de pago o despliegue público.

## Pendientes
Administración de usuarios de producción, revocación de permisos comerciales, precios editables auditados, contabilidad real, medición de costos de IA, panel administrativo remoto seguro y separación de datos locales por cuenta. Los pagos siguen desactivados. Los gastos manuales no se sincronizan con otros servidores.
