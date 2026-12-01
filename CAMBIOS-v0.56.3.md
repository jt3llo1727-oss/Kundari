# Kundari 0.56.3 · Paquete 20 · Auditoría de preproducción

Base acumulativa: 0.56.2. No cambia el puerto, el espacio IndexedDB ni el diseño aprobado del editor. No se activan los pagos.

## Hallazgos y correcciones

- **Pérdida de cambios entre pestañas:** el guardado completo antes podía reemplazar silenciosamente una biblioteca más reciente. Guardado, restauración y eliminación conjunta de metadatos/binarios ahora comprueban la revisión local y la actualizan en la misma transacción. Una pestaña desactualizada recibe `WORKSPACE_CONFLICT`; el diagnóstico no restablece su revisión esperada. Las escrituras de una misma pestaña se serializan. El aviso ofrece descargar la copia en memoria sin modificar la biblioteca del navegador. Si falta un adjunto, no se fabrica una copia completa; se indica exportar los apuntes individuales. Cierra todas las pestañas anteriores a 0.56.3 antes de actualizar: esas versiones no conocen el control de revisión nuevo.
- **Respaldo móvil HTTP:** si no hay Web Crypto, la exportación exclusivamente local permite descargar el formato anterior sin SHA-256 tras consentimiento explícito. Se mantiene la exigencia de SHA-256 para copias del servidor. Una copia no sellada no verifica la integridad criptográfica.
- **Actualizaciones:** el botón Aplicar comunica los fallos de guardado y no solicita actualizar el service worker si el guardado falla.
- **Diagnóstico:** muestra revisión local, detecta adjuntos que no son Blob y corrige el texto desactualizado sobre el piloto HTTPS de sincronización. El worker no intercepta `/api` ni `/api/…` y conserva la cabecera de longitud en errores de rango.

## Evidencia de pruebas

- `npm test`: 675 pruebas superadas, 0 fallos; las tres nuevas utilizan un doble transaccional de IndexedDB y comprueban escrituras en conflicto, restauración y borrado bloqueados, serialización y consentimiento para copia sin huella.
- `npm run check`: correcto.
- `python tests/package563_ui.py`: Chromium aislado con almacenamiento simulado; aparece el aviso, se descarga un JSON que contiene los cambios en memoria y no se altera la copia guardada.
- `python tests/package563_browser.py`: prueba optativa con navegador real y servidor localhost; no verificada aquí porque la navegación del navegador de pruebas está restringida. Ejecutar en una máquina de desarrollo normal. No afirmar que se probó IndexedDB real entre pestañas.
- Las pruebas automáticas incluyen módulos anteriores; no equivalen a probar individualmente cada función en dispositivos físicos.

## Bloqueadores antes de usuarios de pago

| Prioridad | Área | Estado / acción |
|---|---|---|
| Crítica | Aislamiento local | Dos cuentas en el mismo perfil de navegador comparten la biblioteca local. Separar por cuenta, diseñar migración explícita y evitar transferencia no autorizada. Mientras tanto perfiles de navegador separados. |
| Crítica | Producción | Dominio HTTPS, despliegue, límites y autenticación de API, backups externos, recuperación comprobada, observabilidad, auditoría de seguridad y privacidad. No publicar el puerto de desarrollo. |
| Alta | IA móvil | La vista LAN HTTP no admite cuentas ni IA; el piloto HTTPS admite cuenta y respaldos, no IA remota. Configurar servicio autenticado y seguro. |
| Alta | Sincronización | Manual, sin fusión de cambios. Probar conflictos de dispositivos y recuperación con archivos grandes. No hay cifrado de extremo a extremo. |
| Alta | Cuentas | Verificación de correo, recuperación de contraseña, eliminación de cuenta y gestión segura de sesiones de producción. |
| Alta | Servicios IA | Ollama respondió en la Mac según la usuaria; velocidad y calidad pendientes de medir. Búsqueda Brave, visión, generador de imágenes y transcripción requieren proveedores reales. |
| Media | Editor y exportaciones | Pruebas de escritura larga, paginación, PDF en Safari, Word complejo, adjuntos y recuperación. |
| Media | Comunidad | Publicación real y paquetes completos, revisión de 60 variantes de plantillas, moderación y licencias. |
| Media | Kiremi | Prendas superpuestas 2D; ropa completa y miniaturas pendientes. |
| Alta | Monetización | Mantener desactivada hasta validar cuentas, producción, costos y condiciones. |

Siguiente: paquete 21, infraestructura de producción y dominio; preparar el despliegue, no declarar publicado sin verificarlo.
