# Kundari v0.28.16 — Interface Refinement

Base: ZIP v0.28.15. Mismo puerto, almacenamiento, proyecto y esquema de datos. No se migra ni borra el contenido de los usuarios.

## Comprobaciones
- `npm run check`: correcto.
- `npm test`: 270/270 pruebas aprobadas, incluidas tres pruebas nuevas. Se ajustó la prueba visual del sol para verificar la máscara cromática sin perder sus 16 rayos ni eliminar los recursos originales.
- Chromium aislado, módulos reales y almacenamiento simulado: acceso/registro y bienvenida adaptables; portada frontal sin vistas adicionales; ancho del lomo 15% guardado; cuadrícula 5 × 5 mm guardada y miniatura escalada a 9.14 px; Mi día y Tu progreso de 587 × 300 px ambos con configuraciones antiguas dispares; botón superior duplicado eliminado y acceso flotante inferior funcional; modo solo iconos y retorno a modo completo; tutorial navegable e historial; sin excepciones JS durante ese recorrido.
- Las imágenes de las guías son capturas de la aplicación probada con datos de ejemplo, no maquetas. Se incluyen en la caché del service worker.

## Alcance y pendientes
- Los menús, formularios, estados vacíos y controles comunes se refinan en los puntos intervenidos; no se ha auditado cada módulo de forma exhaustiva.
- Novedades: historial documentado desde v0.28.14, pasos visuales y botones de acceso. No son aún recorridos con resaltado contextual de controles reales.
- Guardado: el estado sigue la promesa de escritura; el almacenamiento del navegador real, errores de cuota, recuperación y Safari requieren pruebas adicionales.
- Las medidas previamente personalizadas se respetan. Los nuevos predeterminados pueden elegirse mediante el control de medidas estándar; no se altera automáticamente una pauta guardada. La escala de las miniaturas no modifica la medida del documento.
- Pendientes anteriores: cuentagotas, papel importado, márgenes independientes, doble página, recuperación de contraseña, alineación compleja con texto enriquecido. Mascotas sin rediseño.
