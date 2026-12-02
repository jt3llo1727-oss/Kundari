# Kundari v0.92.0 — Comunidad conectada

Actualización incremental de 0.91.0. Conserva el diseño, los temas, las preferencias regionales, los apuntes y el resto de las funciones existentes.

- Perfil público voluntario: alias, biografía y fotografía opcional, independiente de la foto privada. JPG, PNG o WebP de hasta 5 MB en el selector; el navegador recorta y reencuadra a 128 × 128, genera JPEG pequeño y retira los metadatos APP/comentarios. El servidor valida tipo, dimensiones, estructura básica y tamaño. Permite cambiar o retirar la foto, y ocultar el perfil elimina sus publicaciones y conexiones. No es un sistema de análisis de imágenes o moderación automática.
- Seguimiento: conserva los contadores y las funciones seguir/dejar de seguir. Los avisos se generan para el destinatario al recibir un seguidor o al publicarse un recurso de un creador seguido. Bandeja interna en Comunidad, carga al abrir, actualización manual y marcado de lectura por cuenta. Se retiran los avisos asociados al ocultar el perfil o retirar la publicación. No hay correo, push ni avisos del sistema operativo. Historial acotado: 50 avisos visibles por cuenta y 1,000 almacenados globalmente.
- Plantillas: crear una plantilla gratuita de uso personal a partir de 1–8 encabezados, con título, descripción y confirmación de permiso de publicación. Vista de secciones y botón para duplicar como un nuevo apunte privado editable en Mi biblioteca. No publica notas existentes ni archivos, no distribuye plantillas de pago, ni importa diseños avanzados. Los encabezados se escapan antes de generar HTML.
- Persistencia: utiliza el mismo registro pilot900.json y las protecciones de sesión del piloto privado. Se agregan campos compatibles con registros anteriores. No requiere SQL adicional si se aplicó la migración 0.91.0. Render necesita KUNDARI_COMMUNITY_PILOT=1 y KUNDARI_CLOUD_MODE=account-pilot para habilitar el piloto. Mantener una sola instancia y acceso privado. Si aún no aplicaste la migración 0.91.0, aplica primero deploy/supabase910.sql.
- No modifica los pagos: SPEI, pedidos y revisiones siguen siendo simulaciones; no se vincula Banco Plata, no se incluyen datos bancarios personales, no se cobran ni acreditan Soles reales. La traducción integral, los cobros reales, moderación comercial, seguridad auditada y tiendas siguen pendientes.

## Validación

- 759/759 pruebas Node; npm run check aprobado.
- Prueba de API HTTP de Render local con Supabase simulado: seguimiento, plantilla, avisos, lectura aislada y persistencia tras reiniciar; pedidos y administración continúan bloqueados en Render.
- Prueba Chromium aislada de la interfaz de Comunidad a 390 y 1440 px con datos ficticios; creación del formulario, callback de duplicación, lectura de avisos y conversión de foto. El JPEG real de Chromium fue aceptado por el validador del servidor. La prueba de interfaz usa un callback simulado, no el guardado real de un apunte en el dispositivo del usuario. Falta comprobar el recorrido completo en el despliegue real, Safari, otros dispositivos y Supabase real.
- No se realizó despliegue ni auditoría externa. Comunidad continúa como beta privada limitada.

## Actualización desde 0.91.0

```sh
git apply --check Kundari-v0.92.0.patch.txt && git apply Kundari-v0.92.0.patch.txt && git status --short
npm test
npm run check
```
