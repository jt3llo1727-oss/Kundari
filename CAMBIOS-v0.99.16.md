# Kundari 0.99.16 — Ayuda, Comunidad y vista previa

Actualización acumulativa desde 0.99.14. Incluye las correcciones de 0.99.15 (actualización automática, recuperación en /actualizar, recursos por versión y nombre único del compañero). No es necesario instalar 0.99.15 primero.

## Ayuda y accesibilidad
- Revisión de toda la página de Ayuda: un acceso al recorrido inicial (reanudar o reiniciar), un acceso al compañero con su nombre personalizado, novedades, apunte oficial editable y Kundari Voice. El apunte oficial se conserva y no se sobrescriben las ediciones del usuario.
- Tutoriales buscables con una sola entrada por tema; sus pasos se muestran dentro del tutorial, no duplicados en la tarjeta.
- Accesibilidad cognitiva conserva solo sus ajustes; el recorrido inicial explica cómo acceder a ellos y qué es Inicio adaptable, además de mantener el paso de Ayuda con su icono.
- Novedades muestra los cambios de esta entrega, evitando el listado acumulado repetitivo.

## Comunidad y tienda
- Se retira Explorar creadores. El nombre del autor aparece debajo del título de cada recurso y permite abrir su perfil y seguirlo. Se mantiene Siguiendo y el perfil propio; el catálogo sigue siendo local.
- Vista previa más amplia, a pantalla completa en móvil. Metadatos y herramientas se consultan bajo Detalles del recurso; las páginas ocupan la zona principal.
- Ajuste al ancho, plantilla completa y zoom 75/100/125/150 %. Se aplica el zoom a todos los documentos del recurso. Se conservan ejemplo editable, formato para rellenar, adquisición y exportación del paquete.
- La vista usa el HTML y configuración existentes de las plantillas oficiales; recursos portátiles conservan su formato simplificado. No se añade una nueva paginación de documentos ni se modifican las 30 plantillas.

## Avatares
- Se eliminan bordes, sombras y adornos superpuestos de las superficies de foto de perfil; las fotos se recortan de forma circular. El logo se conserva y se evita repetir su máscara. No se reemplazan los archivos gráficos originales. Si las rayitas están incorporadas en un archivo gráfico específico, hará falta revisar ese archivo original.

## Verificación
- npm run check: correcto.
- npm test: 815/816 correctas; 4/4 nuevas pruebas y 3/3 pruebas de 0.99.15 correctas. La única fallida es la comparación de iconos con los SVG históricos recuperados para la base de pruebas; no se modifican esos archivos.
- Se intentó una prueba visual con Chromium, pero la navegación a localhost fue bloqueada por la política del entorno. Falta verificar visualmente los avatares y el visor en Safari, iPhone e iPad reales, así como la migración de la caché de los usuarios antiguos.
- El parche acumulativo se comprueba sobre una reconstrucción limpia de 0.99.14. No requiere cambios en Render, Supabase, precios ni datos de usuarios.
