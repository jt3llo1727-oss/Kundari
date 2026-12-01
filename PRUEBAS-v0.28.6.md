# Invitaciones privadas · 0.28.6

- Base íntegra: v0.28.5. Sin cambios de editor, schema de datos local o autenticación anterior. Se añade una ruta de cuentas protegida, archivo de promociones separado y diálogo en Planes y pagos.
- `npm run check`: correcto. `npm test`: 251/251 (248 anteriores, 3 pruebas nuevas de HTTP real con directorio temporal: autorización, datos inválidos, confirmación manual, códigos de un solo uso en carrera, correo incorrecto, expiración, cancelación, persistencia tras reinicio, hash, privacidad y extensión de periodos).
- `python tests/editor285_isolated.py`: PASS. Regresión de editor y navegación, alineación exacta en 1440/1280/1024/768, almacenamiento simulado Chromium.
- `python tests/promotions_isolated.py`: PASS. Interfaz real del diálogo con adaptador simulado: pestañas, creación, canje, listado y rechazo de segundo uso.
- `python tests/promotions_browser.py`: prueba integral opcional con servidor real; en este entorno Chromium bloqueó la navegación local con ERR_BLOCKED_BY_ADMINISTRATOR. Pendiente ejecutarla en un equipo que permita HTTP local. No se ha comprobado Safari.
- No se realizan pagos, verificación de correo ni control de acceso comercial a funciones. El registro de canje es persistente y de un solo uso en una instancia del servidor. No ejecutar múltiples instancias sobre el mismo archivo.
