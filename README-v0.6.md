# Kundari v0.6.0 — Centro de estudio avanzado
Tu mente, tus reglas.

Actualización acumulativa sobre v0.5. Respalda desde Ajustes, detén el servidor con Control+C, conserva la carpeta anterior, descomprime Kundari-v0.6.zip, abre Kundari-v0.6 en VS Code y ejecuta `npm start`. Recarga http://127.0.0.1:4173/ en el mismo navegador con Cmd+R. La base IndexedDB y el formato de respaldo se mantienen. No borres los datos del sitio.

## Estudio → seis pestañas
- Resumen: pendientes, repasos de hoy, meta diaria, banco, aciertos, gráfica de los últimos 7 días y mazos por materia. Acceso a Pomodoro, Agenda y Estudio clásico.
- Flashcards: las tarjetas anteriores siguen en el mismo arreglo. Puedes crear/editar tarjetas, clasificarlas con el nombre de una materia (o mazo), importar hasta 500 líneas `Pregunta | Respuesta`, filtrar y vincular una nota o un archivo de biblioteca con página de referencia. El repaso avanzado usa una adaptación local de intervalos y dificultad, no el algoritmo exacto de Anki: otra vez (10 minutos), difícil, bien, fácil (1–365 días según historial). Solo se muestran tarjetas vencidas en el repaso. El modo clásico de dos botones y su cuestionario aleatorio se conservan; sus repasos nuevos también se registran en las métricas.
- Preguntas: banco manual independiente de tarjetas. Opción múltiple (2–6 opciones), verdadero/falso, abiertas, casos clínicos abiertos con contexto, explicación y fuentes opcionales. No se incluyen respuestas médicas generadas ni se verifica automáticamente su validez.
- Exámenes: selección aleatoria sin reemplazo, hasta 100 preguntas según disponibilidad, mezcla de opciones, filtros por materia y errores, tiempo opcional (0–180 minutos). Las respuestas se guardan localmente; el intento en curso puede reanudarse al regresar. El plazo continúa durante la ausencia y se aplica al volver. Entregar bloquea las respuestas; las objetivas se califican automáticamente y las abiertas/casos se autoevalúan contra la respuesta modelo. Las omisiones cuentan como incorrectas. Guardar resultado registra la calificación; abandonar no crea un resultado.
- Errores: el último resultado de cada pregunta determina si se incluye en el repaso de errores; una respuesta correcta posterior la retira. Preguntas eliminadas no aparecen en la práctica; su historial puede conservarse.
- Progreso: repasos, intentos, aciertos y detalle de exámenes con respuesta, modelo, explicación y fuentes. Se conservan hasta 10 000 registros de repaso y 200 exámenes. No se inventa historial previo; las estadísticas se registran a partir de esta versión. Los datos son locales y se incluyen en el respaldo JSON existente. No hay sincronización, cuenta, IA generativa ni validación clínica.

## Ruta revisada
La inteligencia artificial Kairumi se deja para la última etapa previa al lanzamiento. Próxima v0.7: personalización avanzada. Después v0.8 organización académica, v0.9 comunidad, v0.10 infraestructura, v0.11 perfeccionamiento, v0.12 IA y v1.0 lanzamiento. El motor opcional Whisper de v0.5 se conserva, no se añade IA nueva.

## Documentación anterior (v0.5 y anteriores)
# Kundari v0.5.0 — Estudio de audio
Tu mente, tus reglas.

Proyecto acumulativo de v0.4.7. Respalda desde Ajustes, detén el servidor anterior con Control+C, conserva su carpeta y descomprime el ZIP completo. Abre Kundari-v0.5 en VS Code, ejecuta `npm start` y recarga Safari en http://127.0.0.1:4173/ con Cmd+R. Se conserva la misma base IndexedDB. No borres los datos del sitio.

## Grabaciones y clases
En **Audio**: grabar, pausar, continuar, marcar momentos durante la grabación y detener/guardar. Mantén la pestaña y el equipo activos durante la grabación y no cierres antes de que se guarde. Se requiere permiso de las personas grabadas y del micrófono. La grabación usa MediaRecorder y permanece en memoria hasta guardarse; no es un grabador en segundo plano ni garantiza recuperación ante cierre forzado. Para clases largas, guarda por partes. Importa archivos de hasta 50 MiB; los formatos reproducibles dependen del navegador. Puedes renombrar, categorizar y buscar por título, materia, marcadores o transcripción. Los metadatos se incorporan a los respaldos existentes.

Abre un audio: controles nativos, saltos de 15 s, velocidad de 0.5× a 2×, repetición A–B durante la sesión, posición guardada, forma de onda real si el navegador puede decodificar y el archivo es de hasta 20 MiB, marcadores editables y navegables, texto libre y segmentos con inicio/fin y resaltado durante la reproducción. Puedes vincular una nota existente o crear otra con la transcripción y volver al audio desde el editor. Importa TXT/SRT/VTT (hasta 5 MB) y exporta TXT/SRT/VTT, además del original. TXT incluye texto libre y tiempos de inicio; SRT/VTT solo segmentos. No hay diarización, identificación de docentes, corrección automática de términos, mezcla/recorte ni sincronización en nube.

## Transcripción automática local opcional (no incluida como motor instalado)
Sin instalación adicional, todas las herramientas manuales y la importación de subtítulos están disponibles. El botón Transcribir audio se habilita si se configura el ejecutable Whisper local. La integración usa la CLI del paquete `openai-whisper`, que necesita Python compatible, FFmpeg y los modelos descargados. No requiere una clave de API ni envía grabaciones a un servicio de transcripción remoto. Primera instalación/modelo requieren Internet y espacio; el procesamiento usa CPU (FP16 desactivado). La calidad, duración y compatibilidad dependen del equipo y los modelos. La ejecución con Whisper real todavía no se ha verificado en este entorno. El límite del endpoint es 50 MiB, una solicitud a la vez, 30 min. El servidor solo lo admite si está enlazado a loopback. Los archivos temporales se eliminan al terminar normalmente; una interrupción abrupta del proceso puede dejar temporales. Usa grabaciones autorizadas y revisa siempre términos médicos y resultados.

### Activación opcional en Mac
Si ya tienes Whisper y FFmpeg, localiza el ejecutable `whisper` con `command -v whisper`. En la terminal de la carpeta Kundari, después de detener el servidor anterior, ejecuta:

```bash
KUNDARI_WHISPER_BIN="$(command -v whisper)" KUNDARI_WHISPER_MODEL=base npm start
```

Si no están instalados: se requiere instalar FFmpeg (por ejemplo, `brew install ffmpeg` si tienes Homebrew) y Whisper en un entorno Python compatible. Un ejemplo, sujeto a compatibilidad de tu instalación:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install openai-whisper
KUNDARI_WHISPER_BIN="$PWD/.venv/bin/whisper" KUNDARI_WHISPER_MODEL=base npm start
```

No necesitas realizar estos pasos para el resto de Kundari. Después, recarga Safari, abre una grabación, elige español/inglés/detección y pulsa Transcribir audio. La transcripción sustituye los segmentos anteriores solo si se obtiene un resultado válido; se pide confirmación. No modifica el audio original. No se promete transcripción instantánea ni precisión clínica. Kairumi como asistente generativo continúa pendiente.

## Documentación anterior (v0.4.7 y previas)
# Kundari v0.4.7 — Compatibilidad e intercambio de documentos
Tu mente, tus reglas.

Versión acumulativa creada a partir del ZIP completo v0.4.6. Se mantiene el puerto 4173, la base IndexedDB existente y los módulos anteriores. Exporta un respaldo desde Ajustes antes de actualizar; conserva la carpeta anterior. Detén el servidor con Control+C, descomprime el ZIP, abre la nueva carpeta en VS Code y ejecuta `npm start`. Abre http://127.0.0.1:4173/ y recarga con Cmd+R. No borres los datos de Safari.

## Nuevas funciones
- **Mis apuntes → Importar documento** o **Archivo → Importar documento**: crea una nota nueva, sin sobrescribir la actual. DOCX (texto, estilos de título comunes, formato directo, listas simples, tablas e imágenes raster compatibles); PPTX (texto e imágenes por diapositiva, no diseño fiel); Markdown (títulos, párrafos, listas simples, énfasis, citas, código) y TXT. Los archivos Office se abren localmente: ZIP almacenado o comprimido DEFLATE, límites de tamaño, CRC y XML sin entidades externas. No ejecuta macros ni descarga vínculos externos. Se limita a 50 MB por archivo y 100 MB descomprimidos declarados. La descompresión requiere soporte de DecompressionStream('deflate-raw') en el navegador. No importa DOC/PPT antiguos, documentos cifrados ni toda la estructura OOXML. Algunos estilos, tablas complejas, gráficos, ecuaciones, objetos y diseño se simplifican u omiten. Conserva el original fuera de Kundari.
- **Archivo → Exportar**: HTML, DOCX, TXT, Markdown y PDF mediante impresión (no generación PDF independiente). Markdown pierde estilos complejos e imágenes (se indica un marcador); las tablas simples se exportan como texto de tabla Markdown. El exportador DOCX anterior conserva su soporte básico, ahora con encabezado, pie y campo PAGE opcional; no se promete fidelidad completa.
- **Disposición → Encabezado y pie**: personaliza textos y activa numeración. Se guardan por nota y se aplican a vista previa y exportación Word. La impresión antigua sigue disponible; para que se incluyan encabezados y pie, usa la nueva vista vertical.
- **Vista → Vista vertical / impresión**: hojas consecutivas de solo lectura, tamaño, orientación y márgenes según la nota, distribución aproximada por bloques y saltos explícitos. La vista permite imprimir o guardar PDF si ningún bloque excede una hoja. Si hay un bloque demasiado alto, se desactiva la impresión de esta vista para evitar recortes; utiliza la impresión normal. No cambia el motor de edición horizontal. No es paginación editable vertical ni reproduce exactamente Word. La apariencia de exportación depende de las fuentes instaladas y del navegador.
- La exportación PNG del documento completo todavía está pendiente; se conservan PNG de lienzo y escritura manual. Pendientes también importación/exportación avanzada fiel, impresión verificada en Safari, paginación editable vertical y compatibilidad de PDFs avanzada.

## Documentación de la v0.4.6 y anteriores
# Kundari v0.4.6 — Escritura manual avanzada

Actualización acumulativa del ZIP v0.4.5 proporcionado por la usuaria. Respalda en Ajustes, conserva la carpeta anterior, detén su servidor (Control+C), descomprime el ZIP completo, abre la carpeta en VS Code, ejecuta `npm start` y recarga http://127.0.0.1:4173/ en el mismo Safari con Cmd+R. No borres los datos del sitio ni cambies el puerto. No requiere dependencias nuevas.

## Cuaderno de escritura
Abre una nota y pulsa **Mano alzada**. La barra superior incluye bolígrafo, estilográfica, lápiz, resaltador, borrador, lazo, regla/línea, rectángulo, elipse y flecha. Elige color, grosor y opacidad; guarda hasta ocho colores favoritos en la hoja. El resaltador es translúcido, el lápiz tiene opacidad suave y el bolígrafo/estilográfica admiten grosor variable si Pointer Events proporciona presión de un lápiz digital. Solo lápiz digital ignora ratón y tacto en el área de dibujo (no es rechazo de palma nativo). Puedes ocultar los ajustes para ampliar la superficie. El papel puede ser blanco, crema, rayado, cuadriculado, punteado o transparente.

- Borrador parcial: corta el trazo donde pasa el borrador (aproximado mediante segmentos). Trazo completo: elimina la línea que toca. Las figuras cortadas pasan a trazos de pluma.
- Lazo: rodea los trazos, arrastra dentro de la selección para moverlos; usa los botones de tamaño, duplicar o eliminar. El área tiene límites fijos.
- Historial de 20 cambios en la sesión abierta. El dibujo vectorial y el papel se guardan en la nota y el respaldo JSON. Al reabrir se conservan los trazos, no el historial de deshacer. Los dibujos antiguos insertados como PNG siguen siendo imágenes.
- PNG descarga la hoja de 1200 × 850. Insertar en nota crea una imagen estática; el original se conserva editable en Mano alzada. Las imágenes insertadas no se actualizan automáticamente.
- Una hoja de escritura independiente por nota. Límites de 1500 trazos y 180000 puntos; evita dibujos enormes y conserva respaldos. Sin reconocimiento de escritura, OCR, reconocimiento automático de figuras, motor de lápiz nativo ni integración directa de los trazos sobre el documento o PDF. El soporte real de Apple Pencil y Safari requiere comprobación.

## Documentación heredada
# Kundari v0.4.5 — Documentos conectados

Actualización acumulativa de v0.4.4. Ejecuta `npm start` y abre http://127.0.0.1:4173/. Conserva el respaldo previo y la misma dirección local. No requiere instalar dependencias nuevas.

## Novedades inspiradas en Craft
- Escribe `/` al principio de un párrafo independiente, filtra por nombre y elige con clic o flechas y Enter. Escape cierra el menú. Incluye 13 comandos.
- Insertar → Organizar bloques (también en Vista): reordena bloques completos por arrastre o flechas; duplica y salta a un bloque. Se manejan elementos de primer nivel, no filas internas ni objetos del lienzo.
- Insertar → Desplegable: edita el título y contenido. Pulsa el triángulo para plegar o desplegar.
- Referencias → Vincular nota: selecciona otro documento. Cmd/Ctrl + clic abre el enlace interno. Referencias → Enlaces entrantes muestra las notas que enlazan a la actual.
- Referencias → Subpágina: crea una nota independiente vinculada en ambas direcciones, en la misma materia. No es una jerarquía de permisos ni una base de datos.
- Mis apuntes → Nota de hoy: crea o recupera una única nota diaria local.

## Límites
No hay colecciones relacionales, sincronización, colaboración ni publicación web real. Los cambios directos de orden de bloques no están integrados al historial nativo de deshacer; guarda una versión antes de reorganizar. Los desplegables e hipervínculos internos pueden simplificarse al exportar a Word. La paginación vertical sigue pendiente. Pruebas de interacción realizadas en Chromium con almacenamiento en memoria; falta Safari e IndexedDB real.

---

## Documentación heredada de v0.4.4

# Kundari v0.4.4 — Lienzo creativo

Arranque: `npm start` en la carpeta del proyecto. Abre http://127.0.0.1:4173/. Conserva la versión anterior y exporta un respaldo desde Ajustes antes de actualizar.

## Novedades de v0.4.4
Abre una nota y pulsa **Lienzo libre** (en las pestañas del editor o en Insertar). El lienzo independiente de 900 × 600 conserva una composición editable por nota. Añade texto, formas, líneas, flechas e imágenes PNG/JPG/WebP. Selecciona un objeto para arrastrarlo, cambiar el tamaño desde su esquina o editar sus propiedades (posición, dimensiones, giro, colores, borde, opacidad y sombra). El texto admite saltos manuales, tres familias y negrita. Las capas se ordenan, duplican, bloquean y ocultan. Hay cuadrícula, ajuste durante arrastre, centrado y deshacer/rehacer durante la sesión. Usa Ejemplo visual para explorar; pide confirmación antes de reemplazar una composición existente.

**Insertar en nota** convierte el diseño a PNG de 1800 × 1200 y lo inserta como imagen; el original se conserva editable en Lienzo libre. Si modificas el original, las imágenes insertadas no se actualizan automáticamente. También puedes exportar PNG o SVG. No requiere API ni servicios externos. Máximo 100 objetos; las imágenes importadas tienen límite de 5 MB cada una. Conviene usar imágenes pequeñas y respaldar regularmente.

Pendientes: varios lienzos independientes por nota, agrupación/multiselección, máscaras, degradados, ajuste automático de texto, controles de rotación directa, edición de objetos sobre la hoja paginada, eliminación de fondo, colaboración y paginación vertical. El lienzo no es una réplica completa de Canva.

## Documentación anterior (v0.4.3)
# Kundari v0.4.3 · Herramientas profesionales de documentos

**Novedades:** diez pestañas: Archivo, Inicio, Párrafo, Insertar, Diseño, Disposición, Referencias, Revisar, Vista e Historial. Búsqueda literal, reemplazo global con respaldo local, cambio de mayúsculas/minúsculas, estadísticas, símbolos, referencias manuales, espaciado de párrafos y versiones manuales (hasta ocho por nota). Conserva barra superior/lateral, menú plegable y modo Enfoque.

En **Revisar** encontrarás Buscar / Reemplazar, Mayúsculas / minúsculas, Contar palabras y Versiones guardadas. En Archivo puedes guardar una versión. En Referencias puedes insertar símbolos o una referencia manual (no genera bibliografía automática). En Disposición puedes cambiar el espacio de un párrafo seleccionado. La búsqueda opera dentro de cada fragmento de texto; no atraviesa cambios de formato. El historial guarda título y HTML, no archivos externos ni opciones de página. Antes de restaurar o reemplazar se crea otra copia. El historial es local, no es control de cambios colaborativo.
**Tu mente, tus reglas.**

Proyecto completo acumulativo sobre v0.4.2. Conserva el editor creativo, los cuatro compañeros de Kiremi, la barra superior/lateral, el menú plegable, las notas, el estudio, agenda, audio y demás herramientas. No se cambia la base de datos IndexedDB `kundari-local-v1` ni el puerto 4173.

## Actualizar en Mac (sin instalar nada adicional para la biblioteca base)
1. Exporta una copia de seguridad en Ajustes de tu versión actual y conserva su carpeta.
2. Detén el servidor anterior en la terminal con Control+C.
3. Descomprime `Kundari-v0.4.3.zip` y arrastra la carpeta `Kundari-v0.4.3` a Visual Studio Code. Si confías en el ZIP, habilita esta carpeta (no todas las carpetas).
4. Terminal → New Terminal → `npm start`.
5. Abre http://127.0.0.1:4173/ en el mismo Safari y perfil de antes. Recarga con Cmd+R y comprueba v0.4.3. Si ves una versión anterior, recarga otra vez con el servidor activo. No borres datos del sitio. Restaura el respaldo solo si hace falta: restaurar sustituye los datos actuales.

## Biblioteca
- Importa tus archivos originales (máximo 50 MB por archivo, como en v0.3.5). Se guardan localmente. El límite real depende también del almacenamiento del navegador.
- Crea carpetas y subcarpetas. Entra a una carpeta antes de importar o usa las opciones del archivo (···) para moverlo. Al eliminar una carpeta, sus archivos y subcarpetas pasan a la carpeta superior.
- Busca por título, autor o nombre original; filtra por formato y favoritos. El buscador y los filtros recorren toda la biblioteca; sin filtros se muestra la carpeta actual.
- Cambia entre cuadrícula, lista y estantería. Edita título visible, autor, color o importa una portada. Se mantiene intacto el nombre original al descargar.
- Abre un libro. Marca páginas, guarda observaciones, retoma el último libro con Continuar leyendo y vincula un apunte a la página de referencia. Con el visor nativo la página de referencia se elige manualmente; no se sincroniza con el desplazamiento interno de Safari.
- Imágenes: lápiz y marcador con color, deshacer el último trazo de la página y exportar la imagen anotada como PNG. Los trazos se guardan separados del archivo original.
- Texto: vista local, búsqueda de coincidencia y descarga. Word, PowerPoint, Excel, EPUB y otros formatos se almacenan y descargan; todavía no cuentan con renderizado/edición nativa. No hay OCR.
- En el lector, abre **Abrir apuntes** y crea un documento o elige uno existente. Puedes editarlo al lado de la lectura, vincular páginas y abrirlo en el editor completo. En el editor, despliega Fuentes de biblioteca para volver al libro. Las pantallas pequeñas apilan los paneles. Los vínculos se guardan en la nota y respaldo, no se exportan como citas automáticas a DOCX.

## PDF: dos niveles de funcionamiento
Sin dependencias externas: vista PDF nativa del navegador, página de referencia manual, marcadores, comentarios escritos y apuntes vinculados. Si el navegador no muestra el PDF integrado, usa Abrir PDF en otra pestaña o Descarga. La página de referencia puede no corresponder al desplazamiento real del visor nativo.

**Opcional: lector PDF especializado (PDF.js)**. Con Internet disponible, en la terminal de la carpeta v0.4 (detén primero el servidor con Control+C si está en uso):

```bash
npm run lector:instalar
npm start
```

Recarga Safari. El instalador descarga la versión fijada de `pdfjs-dist` 4.10.38 desde npm, copia el motor y su licencia Apache-2.0 a `public/vendor/pdfjs/` y no cambia el almacenamiento de Kundari. La aplicación intentará utilizarlo localmente para renderizar cada página en canvas, navegar por número de página, buscar texto extraíble y superponer trazos con lápiz/resaltador, exportables como PNG. Si no puede cargarlo, utiliza el visor nativo. El motor no viene incluido en este ZIP: el entorno de creación bloqueó la descarga, así que no se ha probado la instalación ni el renderizado real con PDF.js. No se garantiza compatibilidad hasta probarlo en tu Mac. No se modifican los bytes del PDF original; las anotaciones no se exportan como PDF editado. No hay selección de texto subrayada automáticamente, OCR ni EPUB nativo.

## Datos y privacidad
Todos los archivos y metadatos se almacenan localmente; no hay subida a servidores externos de libros o notas. El respaldo JSON incluye archivos y metadatos nuevos, pero ocupa más espacio que los originales. Conserva respaldos y no uses esta versión como única copia de tus documentos. La IA generativa Kairumi, sincronización, transcripción automática, cuentas y pagos siguen pendientes. Las páginas del editor siguen siendo horizontales como en v0.3.5.

## Pruebas
`npm run check`, `npm test`. Las pruebas de interfaz aislada requieren Python + Playwright + Chromium; consulta PRUEBAS.md. No necesitas instalarlos para usar Kundari. La documentación previa de todas las funciones se conserva en README-v0.3.5.md y otros archivos históricos.

## Planes y pagos
En el menú izquierdo o Ajustes → Ver planes. Los ocho precios de lanzamiento en MXN son una propuesta, no ofertas comerciales activas. Selecciona un plan y confirma la simulación; no se solicitan tarjetas ni datos bancarios. Puedes finalizar la simulación y probar otro plan. La prueba gratuita simulada solo se permite una vez por perfil local. No hay renovación automática ni restricciones a las notas; los plazos se calculan desde la fecha de inicio de prueba. La cancelación termina solo la simulación. El historial local no constituye recibo, factura ni autorización de acceso de pago. Las preferencias y el historial se incluyen en el respaldo existente.

### Antes de activar cobros reales
Elegir proveedor y validar precios, impuestos, costos de IA/almacenamiento, condiciones, reembolsos y formas de pago. Implementar cuentas autenticadas, servidor de cobros y catálogo de precios autoritativo, checkout alojado por el proveedor, confirmación de pagos mediante webhooks firmados y verificación de importes, moneda e idempotencia, gestión de cancelaciones y acceso. No usar el historial local como autorización de pago. No guardar claves secretas ni datos de tarjeta en el navegador. Verificar requisitos de tiendas nativas antes de distribuir aplicaciones. La v0.4.1 no envía solicitudes a proveedores ni crea cobros, transferencias, referencias de efectivo o suscripciones comerciales.
