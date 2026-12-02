# Kundari 0.59.0 — Optimización de transferencia

Base: v0.58.0. No se modifican las hojas de estilo, la estructura de la interfaz, los datos de las cuentas ni sus formatos de almacenamiento.

- Compresión gzip negociada para recursos públicos de texto de entre 1 KiB y 2 MiB, tanto en el servidor local como en los modos de despliegue que usan static520. No se comprimen respuestas de API, imágenes binarias ni rangos de archivos.
- Caché en memoria de representaciones comprimidas: máximo 8 MiB y 256 entradas; máximo cuatro compresiones simultáneas. Si no procede comprimir, se sirve el recurso original.
- Validadores HTTP separados por representación, Vary: Accept-Encoding, conservación de Cache-Control: no-store para HTML principal, worker y metadatos de versión. Las peticiones HEAD conservan los metadatos sin enviar cuerpo.
- Actualización de la caché offline por versión, conservando la lista de recursos. Las respuestas parciales de la caché no heredan cabeceras de compresión incompatibles.
- Cuatro nuevas pruebas automatizadas. Las pruebas antiguas que fijaban el nombre de caché se actualizan sin eliminar sus comprobaciones de recursos.

## Medición local

En peticiones HTTP locales, app.js y styles.css suman 1,600,874 bytes sin compresión y 389,146 bytes con gzip (75.7 % menos de cuerpo transferido, sin contar cabeceras). No es una medición del tiempo de carga, del peso total de la aplicación, ni del rendimiento de Render. El código fuente y los recursos gráficos mantienen su tamaño; la modularización, la reducción del trabajo del navegador y la optimización de imágenes requieren una etapa posterior.

No se cambia el límite de sincronización de 1 MiB, ni se habilitan IA remota o pagos. No se ha desplegado ni verificado el servicio real de Render o Safari físico.
