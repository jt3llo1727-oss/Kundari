# Kundari 0.56.0 — Paquete 17: cuentas, almacenamiento y privacidad

- Ajustes → Cuenta y sincronización → Privacidad y almacenamiento: inventario de la cuenta autenticada, sesiones activas, vencimiento de sesión, cantidad y tamaño aproximado de revisiones privadas. No devuelve hashes, contraseñas, tokens ni el teléfono completo.
- Exportación manual del respaldo local o de la revisión actual del servidor en JSON, sin restaurar ni sobrescribir los datos. Verificación de integridad de la revisión remota.
- Cierre de otras sesiones de la misma cuenta, con confirmación explícita. Conserva la sesión actual, los apuntes y las copias. No revoca operaciones ya iniciadas. Las sesiones son en memoria y se pierden al reiniciar el servidor.
- El piloto HTTPS admite los nuevos controles y cambio de contraseña, no las API de IA ni administración. HTTP por Wi-Fi sigue siendo una vista local sin acceso a cuentas.
- Se conserva el directorio de datos de cuentas (~/.kundari-data por defecto), los nombres de almacenamiento del navegador, el control de revisiones y el diseño existente. No se migran ni se borran datos.

## Inicio
`npm i` y `npm run start:ia:cel` desde la carpeta de la nueva versión. El acceso HTTPS es opcional y utiliza la configuración del paquete 16 (`npm run start:ia:sync`).

## Alcance y límites
Las contraseñas locales ya se almacenan con scrypt y sal individual; los archivos de respaldo no están cifrados de extremo a extremo. La cuenta del servidor no separa los apuntes locales del mismo perfil de navegador. Usar perfiles de navegador independientes en equipos compartidos. No hay verificación de correo ni recuperación automática de contraseña para las cuentas locales; la eliminación completa de cuenta, el aislamiento local por cuenta y la política de retención de producción quedan pendientes. No es una auditoría de seguridad ni una certificación de cumplimiento legal. No se habilitan cobros.

## Verificación
665 pruebas automáticas aprobadas; comprobación de sintaxis; prueba de la interfaz de privacidad y revocación en Chromium con transporte simulado. Las pruebas HTTP reales verifican autorización, inventario privado, ausencia de secretos, cierre de sesiones y preservación de respaldos de la misma y otras cuentas. Las exportaciones nuevas reutilizan el respaldo existente; no se ha probado su descarga desde Safari en esta versión.
