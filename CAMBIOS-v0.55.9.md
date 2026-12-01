# Kundari 0.55.9 — Paquete 16 · Sincronización entre dispositivos

## Disponible
- Conserva la base 0.55.8 y el almacenamiento local.
- Ajustes → Cuenta y sincronización → Comprobar sincronización: compara la huella SHA-256 de una copia completa con la revisión remota y la última base coincidente de esa cuenta en ese navegador. Informa de coincidencia, cambios locales, cambios remotos, divergencia o falta de base. No modifica apuntes.
- Enviar copia local conserva la confirmación y exige la revisión esperada en el servidor. Recuperar copia conserva las dos confirmaciones y la descarga del respaldo local previo. No se fusionan notas automáticamente; las revisiones anteriores siguen disponibles según los límites de almacenamiento.
- Nuevo piloto HTTPS de red privada, optativo, en puerto 4443 por defecto. Comparte las mismas cuentas y revisiones de la Mac. Solo permite endpoints de cuenta básica y copias; no expone la IA, administración, ni servicios sociales. El acceso HTTP móvil existente continúa siendo una vista local sin API.

## Iniciar normalmente (sin cambiar la configuración actual)

```sh
npm i
npm run start:ia:cel
```

## Activar el piloto HTTPS (requiere preparación técnica)

Obtén un certificado TLS válido para la dirección IP privada actual de la Mac, firmado por una autoridad que los dispositivos de prueba confíen. Guarda la clave privada únicamente en la Mac, fuera de `public` y del ZIP. No ignores avisos de seguridad del navegador. Si no cuentas con ese certificado, sigue usando el modo local hasta configurar el servicio HTTPS.

```sh
KUNDARI_SYNC_CERT=/ruta/al/certificado.pem KUNDARI_SYNC_KEY=/ruta/a/clave.pem npm run start:ia:sync
```

O usa `npm run start:sync` con las mismas variables para probar exclusivamente cuentas y sincronización sin iniciar Ollama. El servidor imprime la URL HTTPS exacta. Se valida que la IP sea privada, que la clave corresponda al certificado y que esté vigente. No se abre HTTPS si falta la configuración. La Mac permanece en `http://127.0.0.1:4173/`. Conecta ambos dispositivos a una red de confianza; no abras puertos en el router. Si la IP cambia, necesitarás un certificado válido para la nueva IP. HTTPS y HTTP tienen almacenamiento de navegador independiente: no borres datos ni cambies de dirección sin respaldo.

1. En la Mac abre Ajustes → Cuenta y sincronización, inicia sesión con una cuenta de prueba y envía una copia local tras revisar la confirmación.
2. En el dispositivo móvil abre la URL HTTPS impresa (sin advertencias de certificado) e inicia sesión con la misma cuenta de prueba.
3. Abre Comprobar sincronización. Si no hay una base común, revisa ambas copias. Recuperar copia reemplaza todo el espacio local: conserva primero un respaldo independiente y confirma explícitamente.
4. Después de editar, vuelve a comprobar antes de enviar o recuperar. Si ambos dispositivos cambiaron, guarda ambos respaldos y decide manualmente. El servidor rechaza escrituras de revisión desactualizada (409).

## Límites
Piloto de instantáneas completas, no sincronización automática, en tiempo real ni fusión de apuntes. Incluye solo los datos que están en el respaldo existente, con límite de 80 MiB de JSON incluyendo binarios. No se garantiza incluir historial local separado ni credenciales. El transporte TLS no cifra de extremo a extremo los datos del servidor. No hay certificado de producción, autenticación móvil por proveedores externos, almacenamiento aislado por cuenta dentro del navegador ni IA móvil. No compartir equipos/perfiles de navegador. No habilita pagos. La prueba HTTPS se hizo con certificado de prueba confiado explícitamente por clientes Node, no con Safari/iOS.

## Verificación
662 pruebas automatizadas (incluidas cuatro nuevas), comprobación de sintaxis. La prueba HTTPS real registra en HTTP local, sube un respaldo, inicia sesión desde otro cliente TLS, descarga y escribe una revisión, rechaza escrituras antiguas, accesos a otra cuenta, IA y administración. No se ha probado en dispositivos físicos.
