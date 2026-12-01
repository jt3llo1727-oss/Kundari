# Kundari 0.55.5 · Kairumi Paquete 12

Cierre de las bases de los 12 paquetes. Esta distribución sigue siendo un piloto local, no una versión lista para producción.

- Chat → tres puntos → Diagnóstico y disponibilidad: comprobación de la versión del servidor, estado del modelo conversacional, modelo visual, configuración de Brave y Whisper, límites de acceso móvil y estado de pagos/publicación. Solo consulta estados locales, no envía conversaciones, claves ni documentos. Configurado no equivale a probado.
- `npm run diagnostico` desde una segunda terminal con Kundari en ejecución. Respeta PORT y solo consulta la interfaz de loopback.
- HTTP: revalidación condicional ETag para recursos estáticos, sin caché HTTP en HTML, service worker ni release.json. Se mantienen los rangos de archivos y la caché offline versionada. No se borra el almacenamiento de apuntes.
- Misma dirección y datos locales. Los pagos y API remotas siguen desactivados.

## Arranque

`npm i` y `npm run start:cel` para vista local en Mac y celular. El móvil necesita la misma Wi-Fi. Para IA en Mac, instalar y abrir Ollama, ejecutar `ollama pull qwen2.5:3b`, luego iniciar con `KAIRUMI_MODEL=qwen2.5:3b npm run start:cel` (detener antes el servidor anterior). La descarga del modelo no está incluida en el ZIP.

## Verificación

644 pruebas Node, comprobación de sintaxis npm run check, flujo aislado Chromium del diagnóstico con respuestas simuladas y prueba de diagnóstico contra servidor real sin proveedores configurados. No se verificó inferencia de Ollama, Whisper, Brave, dispositivos físicos ni seguridad de producción.

## Condiciones pendientes antes de lanzamiento

1. Validar generación, visión, web, audio y exportación con proveedores reales y medir latencia, calidad y costos.
2. Alojamiento HTTPS, autenticación segura, aislamiento de cuentas y pruebas de sincronización/respaldo/restauración entre dispositivos; la vista Wi-Fi no habilita API privadas.
3. Revisar seguridad de servidor y almacenamiento, control de consumo por usuario, monitorización y recuperación ante fallos; pruebas de carga.
4. Verificar permisos, textos legales, accesibilidad y pruebas en Safari/iPhone/iPad, Windows y Android.
5. Configurar cuenta de fundadora y pagos de prueba, luego cobros reales solo cuando se decida. No introducir credenciales en el cliente.
6. Revisar las otras aplicaciones, sus conectores y validación especializada de contenido clínico; no se consideran desplegadas.
7. Completar ropa de mascotas y calidad individual de plantillas, pruebas de exportación y publicación.
