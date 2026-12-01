# KUNDARI · v0.2.9
**Tu mente, tus reglas.**

Segunda base de desarrollo de la aplicación de notas y aprendizaje de Kundari. Esta entrega es una aplicación web progresiva (PWA), desarrollada en HTML, CSS y JavaScript, con un servidor estático Node.js sin dependencias de terceros. No es todavía una app nativa de App Store ni un producto comercial listo para lanzamiento. El código es editable y ampliable.

## Actualizar a v0.2.9 (Mac)

1. En tu Kundari actual, abre Ajustes > Exportar copia de seguridad y conserva el JSON.
2. En la terminal de VS Code que ejecuta la versión anterior, pulsa **Control + C** para detener el servidor. No borres la versión anterior.
3. Descomprime Kundari-v0.2.9.zip y abre la nueva carpeta Kundari-v0.2.9 en VS Code (File > Open Folder).
4. Abre Terminal > New Terminal y ejecuta `npm start`.
5. En el mismo Safari y perfil normal, vuelve a http://127.0.0.1:4173/ y recarga con Cmd+R. Entra a Ajustes > Mi mascota y configura el nombre y las opciones individualmente. Si no ves v0.2.9 en el pie, recarga otra vez; no borres los datos del sitio.
6. Se conserva el nombre y esquema de IndexedDB y el mismo puerto predeterminado. Tus datos locales deberían seguir allí si usas el mismo origen y navegador. Si no, usa Ajustes > Restaurar copia de seguridad (reemplaza los datos actuales; verifica el archivo antes).

## Novedad v0.2.9: Cerbero semirrealista

Cerbero incorpora doce fotogramas transparentes de marcha, tres cabezas y un solo cuerpo, sincronizados con la distancia. Se mantienen las cuatro especies, retratos de selección y preferencias. El modelo vectorial anterior queda como respaldo. El salto y la escalada reutilizan poses de marcha; no hay secuencias específicas de sueño ni control individual de las cabezas.

## Kiremi sin controles flotantes

En **Ajustes > Mi mascota** puedes cambiar nombre, especie, movimiento, tamaño, interacción, sonido y modo concentración. Kiremi es el nombre predeterminado; los nombres ya guardados se conservan. El hurón usa una secuencia de 12 ilustraciones semirrealistas de perfil con fondo transparente; la marcha avanza según la distancia recorrida, no según un rebote fijo. Se conserva el SVG articulado como respaldo si el recurso no carga. Los retratos del selector no cambian. El camaleón también cuenta con 12 poses semirrealistas sincronizadas con la distancia, con respaldo SVG y marcha lenta. No realiza saltos espontáneos; la escalada sigue reutilizando el ciclo rotado. Cerbero usa 12 fotogramas semirrealistas con respaldo vectorial; el mapache tiene también su ciclo de marcha.

La pausa del hurón es de pie; el salto usa poses reutilizadas y la escalada gira el ciclo de marcha. No hay todavía poses semirrealistas específicas de sueño, salto, trepar o lectura, ni garantía de exactitud biomecánica. El sonido opcional es sintetizado, al tocarlo. Sin controles flotantes; respeta la reducción de movimiento del sistema. No requiere conexión ni compras.

## 1. Ejecutar en tu computadora

Necesitas Node.js 18 o superior (preferiblemente una versión LTS compatible) y un navegador moderno. Descarga y descomprime el ZIP completo. Abre una terminal dentro de la carpeta `Kundari-v0.2.9` y ejecuta:

```sh
npm start
```

Abre **http://127.0.0.1:4173/** en el navegador. No necesitas `npm install`, cuenta, API key ni contratar un servidor. Para detenerlo, pulsa Ctrl+C. Puedes usar `INICIAR-WINDOWS.bat` en Windows, o `sh iniciar.sh` en macOS/Linux.

Si el puerto está ocupado, usa otro puerto (`PORT=4180 npm start` en macOS/Linux; `$env:PORT=4180; npm start` en PowerShell) y cambia la URL. **Los datos se guardan por origen y navegador**: utiliza siempre la misma dirección y puerto si quieres conservarlos accesibles. Exporta una copia de seguridad antes de cambiar de dirección, versión o dispositivo.

## 2. Teléfono y tablet

La interfaz es adaptable. Para probarla desde Safari en un iPhone/iPad o Chrome en Android necesitas servir la carpeta `public` desde un alojamiento HTTPS de confianza. No se incluye alojamiento, dominio ni publicación. Desde un navegador compatible, usa «Añadir a pantalla de inicio»/«Instalar aplicación». El servicio worker está implementado para almacenar la interfaz y los recursos de forma local tras una carga correcta; no se ha verificado su comportamiento offline en un navegador real durante esta entrega. El acceso a micrófono requiere HTTPS o localhost. No confundir la instalación PWA con una app nativa: Apple Pencil especializado, iconos alternativos del sistema, grabación en segundo plano, pagos y sincronización nativa están pendientes.

## 3. Funciones implementadas

| Módulo | Alcance de la versión |
|---|---|
| Bienvenida | Perfil local opcional, actividad, tema y elección de mascota. Sin registro de cuenta remoto. |
| Inicio | Resumen de notas, archivos, tarjetas pendientes, agenda y accesos rápidos. |
| Apuntes | Crear, editar, eliminar, buscar, marcar favoritos, crear/renombrar/eliminar carpetas y mover documentos. |
| Editor | Edición de texto enriquecido del navegador, negrita, cursiva, subrayado, tachado, listas, encabezados, citas, fuentes, tamaños, color, alineación, deshacer/rehacer, tablas básicas, imágenes, plantillas y guardado local. |
| Vista papel | Hoja A4 aproximada para visualizar márgenes. Impresión del navegador con división de páginas en el PDF. **No** es repaginación física automática en vivo estilo Word. |
| Dibujo | Lienzo básico de trazos, con color/grosor, ratón/dedo/lápiz compatible; se inserta como imagen. No edición vectorial del dibujo ni soporte avanzado de presión. |
| Exportación | HTML editable con formato, TXT, e impresión/guardar como PDF mediante el diálogo del navegador. |
| Biblioteca | Importar, conservar, descargar y borrar archivos (máximo 50 MB por archivo); vista de PDF e imágenes admitidas según navegador. Otros formatos se descargan para abrir externamente. |
| Audio | Grabación con consentimiento y permiso, importación, reproducción, descarga, transcripción manual y conversión de ese texto a nota. No transcripción automática. |
| Estudio | Crear/editar/borrar tarjetas, importación pregunta \| respuesta, repaso y programación básica de intervalos. |
| Agenda | Pendientes con fecha/hora y estado completado. |
| Concentración | Temporizador 5/25/50 minutos mientras la app está abierta. |
| Kiremi | Hurón, Cerbero, camaleón, mapache o sin mascota; cambio libre, nombre y preferencia de personalidad. Extracto literal de primeras frases de una nota, sin IA generativa. |
| Diseño | Cuatro temas de interfaz y cinco plantillas iniciales: clase, guía de estudio, comparativa, ticket, caso clínico. |
| Datos | IndexedDB para estado y archivos, exportación de copia JSON que incluye blobs, restauración y borrado con confirmación. |

Los módulos son implementaciones iniciales, no garantías de que toda función esté libre de errores. El navegador puede imponer límites de almacenamiento, formato y compatibilidad. El contenido médico de ejemplo es ficticio y no es un sistema clínico.

## 4. Identidad

- Kundari: nombre de empresa y primera app. Eslogan: Tu mente, tus reglas.
- Kairumi: futuro motor generativo. Kiremi: asistente con mascota opcional. Las capacidades no dependen de la criatura elegida.
- Paleta de referencia: #0B0B0B, #5A0F14, #8B6B57, #D6C8B6, #F6F2EA.
- `assets/logo-referencia.png` conserva un recorte raster de la lámina aprobada; las láminas completas se incluyen en `assets`. No es un archivo vectorial oficial definitivo. El icono solar SVG/PNG es una aproximación técnica provisional para esta PWA, no reemplaza el logo corporativo.
- Mascotas: retratos originales conservados; las cuatro especies usan ciclos de marcha semirrealistas. Accesorios intercambiables y conexión a IA pendientes.

## 5. Estructura del proyecto

```text
Kundari-v0.2.9/
  package.json           comandos y versión
  server.mjs             servidor HTTP local
  INICIAR-WINDOWS.bat    inicio Windows
  iniciar.sh             inicio macOS/Linux
  README.md              este manual
  ROADMAP.md             especificación y plan de ampliación
  PRUEBAS.md             pruebas y limitaciones
  public/
    index.html           punto de entrada
    styles.css           interfaz adaptable, temas e impresión
    app.js               pantallas y controladores
    model.js             modelo y lógica de estudio
    storage.js           persistencia y transacciones IndexedDB
    sw.js                caché de interfaz
    manifest.webmanifest configuración PWA
    assets/              referencias e iconos
  tests/
    model.test.mjs       pruebas unitarias
    browser_smoke.py     prueba opcional de flujo en navegador
```

## 6. Privacidad y mantenimiento

Esta versión no envía apuntes a un proveedor de IA ni transmite datos a una nube. No uses datos clínicos identificables o información sensible en este prototipo: no tiene autenticación, cifrado de datos de aplicación ni auditoría profesional. El almacenamiento del navegador es local pero no es una garantía de permanencia. Usa respaldos periódicos. El archivo JSON de respaldo contiene tus datos y archivos en texto/base64 sin cifrar, por lo que debe guardarse en un lugar privado.

Para comprobar el código ejecuta `npm run check` y `npm test`. La prueba de navegador necesita Python, Playwright y Chromium instalados de manera independiente (consulta PRUEBAS.md). No es un requisito para utilizar la aplicación.

No se incluye API key, facturación, hosting, base de datos remota, ni publicación en tiendas. No introducir claves privadas en el código del cliente. Las funciones de IA y transcripción se conectarán desde un backend autenticado con controles de privacidad y costo.

## Cambios de v0.2

- Rediseño borgoña con portada de inicio, accesos rápidos, navegación inferior móvil y lateral para pantallas amplias.
- Materias con portadas ilustradas y color editable; notas recientes y tarjetas visuales. El ejemplo inicial es opcional y solo se carga en un espacio vacío.
- Editor con barra compacta, resaltador, accesos a dibujo, vista papel y audio. La vista papel no pagina automáticamente; dibujo mediante lienzo separado.
- Cuestionario local de opciones generado a partir de tarjetas del usuario (requiere dos respuestas distintas). No utiliza IA.
- Comunidad y tienda: página informativa sin compras ni publicaciones.
- Se conserva IndexedDB y el formato de respaldo v1. Exporta un respaldo antes de actualizar y usa la misma dirección/puerto para conservar acceso a tus datos.
- Las ilustraciones médicas se recortaron de las referencias visuales aportadas; son recursos provisionales, no material médico validado. El ornamento de libros es SVG.
- `referencias/objetivo-visual.png` es una maqueta conceptual, no una captura ni una prueba de funcionamiento.
- El código anterior se conservó como base; no se afirma paridad exacta con la maqueta.
