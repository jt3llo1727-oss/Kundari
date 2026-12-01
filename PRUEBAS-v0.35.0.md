# Kundari 0.35.0 · Cloud Experience (piloto local)

Base acumulativa: 0.34.9. Mismo origen http://127.0.0.1:4173 y base IndexedDB `kundari-local-v1`. El servidor usa el directorio de datos previo (`~/.kundari-data` o `KUNDARI_DATA_DIR`). No borrar los datos del navegador ni el directorio del servidor.

## Cambios
- Ajustes → Cuenta y sincronización: historial de hasta tres revisiones (actual y dos anteriores), reducido si las copias son grandes. Límite de solicitud: 80 MiB; presupuesto aproximado de archivo de revisiones: 160 MiB.
- El servidor verifica SHA-256 cuando se incluye el sello; las copias antiguas sin sello siguen admitidas. La comparación indica igualdad de la representación de respaldo, no una combinación semántica de cambios.
- Antes de restaurar, se valida el contenido, se ofrece descargar una copia local y se solicita confirmar que fue guardada. Restaurar reemplaza el espacio local; no fusiona cambios. La descarga depende del navegador y no puede certificarse en disco desde la aplicación.
- El borrado de la copia del servidor elimina todas sus revisiones y no elimina datos locales. No se envían datos automáticamente.
- Se conservan las funciones y mascotas anteriores. Las copias incluyen los datos y archivos que ya contempla el esquema de respaldo; no se afirma que sean una imagen completa del navegador.

## Pruebas ejecutadas
`npm test`: 431/431. Incluye peticiones HTTP reales a servidores locales efímeros con directorios temporales; registro, autenticación, permisos, aislamiento, control concurrente, recuperación de revisiones, retención, eliminación y rechazo de huellas incorrectas. Siete pruebas anteriores actualizan únicamente las referencias a la versión de caché. `npm run check`: correcto.

## Pruebas manuales pendientes
1. Abrir Ajustes → Cuenta y sincronización; crear cuenta piloto o entrar con una existente. Exportar respaldo independiente antes de empezar.
2. Crear una nota de prueba, enviar copia; modificarla y enviar otra. Revisar historial y comparar sin modificar datos.
3. Probar recuperación con datos de prueba: descargar la copia local, verificarla en disco, cancelar una vez y confirmar después. Comprobar contenido y archivos.
4. Cerrar sesión y comprobar que el espacio local no desaparece. Probar modo sin conexión y recuperación en Safari/iPad.

## Límites de esta entrega
No hay alojamiento contratado ni desplegado. El servidor es piloto local (puede configurarse detrás de proxy HTTPS, pero requiere revisión de seguridad antes de producción). Sin sincronización automática, fusión por registro, cifrado de extremo a extremo, verificación de correo/teléfono, recuperación de contraseña, cuenta global ni pagos reales. Las sesiones locales expiran y se pierden al reiniciar el servidor. El servidor conserva copias en disco sin cifrado de aplicación; no usar datos sensibles en un despliegue público. El control de revisiones es de un solo proceso. No se han realizado pruebas de navegador para esta entrega ni auditoría de seguridad integral.
