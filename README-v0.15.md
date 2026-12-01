# Kundari v0.15.0 — Escritura y biblioteca 2.0
**Tu mente, tus reglas.**

Proyecto acumulativo sobre el ZIP completo v0.14. Se conservan el servidor, IndexedDB `kundari-local-v1`, el origen `http://127.0.0.1:4173/` y los respaldos v1. Node >=18; sin nuevas dependencias npm.

## Actualización
Exporta un respaldo desde Ajustes y conserva tu ZIP anterior. Si usas cuentas piloto, guarda una copia privada de `~/.kundari-data` con el servidor detenido. Detén el servidor con Control+C, descomprime el nuevo ZIP, abre la carpeta en VS Code, ejecuta `npm start` y recarga Safari en el mismo origen y perfil. No borres los datos del sitio. Utiliza una sola pestaña de edición. Kairumi sigue opcional.

## Escritura y biblioteca 2.0
- Abre **Mano alzada** desde un apunte. La primera hoja conserva el dibujo anterior; puedes crear, duplicar, mover y eliminar hojas (hasta 30). Cada una tiene sus propios trazos, papel y colores favoritos. El historial de 20 cambios es por sesión de hoja y se reinicia al cambiar de hoja; eliminar hojas requiere confirmación y no puede deshacerse. PNG e Insertar en nota actúan sobre la hoja actual. No se escribe directamente sobre el documento de texto.
- El ajuste opcional de líneas y elipses usa geometría local, no IA ni reconocimiento de escritura. La presión y la modalidad solo lápiz digital anteriores se conservan; Apple Pencil y rechazo de palma nativo no se han validado.
- Biblioteca: zoom 100–200%, borrado de trazos completos y exportación de una copia PDF rasterizada con los trazos visibles. Para PDF, instala primero el lector PDF.js con `npm run lector:instalar`; sin él se conserva el visor del navegador. La exportación admite hasta 50 páginas a resolución limitada, pierde texto seleccionable, enlaces, formularios y estructura del original; no incorpora las anotaciones textuales o marcadores como trazos. La imagen original o PDF original no se altera. La exportación a PDF desde una imagen se comprobó; PDF.js real no estaba instalado durante las pruebas.
- EPUB básico sin DRM: lee texto de capítulos XHTML en orden del índice, busca palabras entre capítulos y navega con los botones de página. No reproduce diseño, imágenes, enlaces interactivos ni contenido multimedia. Los EPUB incompatibles permanecen descargables. Límite de 250 capítulos y 150 000 caracteres por capítulo; depende del soporte de descompresión del navegador. No se ejecutan scripts del libro.
- Lectura en voz alta del texto/EPUB o página PDF con texto (hasta 5000 caracteres por acción), mediante la voz disponible en el navegador. No se verificó la salida de audio real; la privacidad y disponibilidad dependen de la voz del sistema. OCR de escaneos, conversión manuscrita a texto y PDF anotado con texto seleccionable siguen pendientes.
- Conserva respaldos: las versiones anteriores no gestionan las hojas adicionales. No edites el proyecto desde una versión antigua. El espacio real disponible depende del navegador y del tamaño de los cuadernos.

## Diseño creativo 2.0
Abre una nota y selecciona **Lienzo libre**. El diseño previo se conserva como primera página; no hay migración destructiva. Cada nota admite hasta 30 páginas de 900 × 600, cada una con hasta 100 objetos. Las páginas se guardan como parte de la nota y de los respaldos locales.
- Añade, duplica, renombra, reordena y elimina páginas. Eliminar requiere confirmación; el historial de objetos (20 pasos) se reinicia al cambiar de página y no deshace operaciones de páginas. Conserva un respaldo antes de borrar páginas.
- Selecciona varios objetos con Mayús + clic sobre el lienzo o las capas; pulsa Agrupar. Arrastra o usa flechas para mover el grupo; Desagrupar devuelve la selección independiente. Las propiedades, duplicación, tamaño, rotación y orden de capa siguen siendo por elemento; Suprimir en el lienzo elimina la selección completa si no contiene objetos bloqueados. No hay transformaciones colectivas avanzadas ni grupos anidados. Usa un teclado para selección múltiple.
- Degradados lineales de dos colores con ángulo para rectángulos, elipses, triángulos y estrellas. Marcos rectangulares, redondeados y elípticos para imágenes; ajuste completo o relleno recortado sin alterar el archivo original.
- Plantillas de diapositiva y pizarra de ideas con objetos editables. Presentar muestra las páginas sin controles de edición, con botones y flechas del teclado. No es un exportador PPTX ni un lienzo infinito.
- Exporta la página actual como SVG o PNG (1800 × 1200). Insertar en nota añade una imagen PNG estática; el diseño original continúa editable. No hay exportación conjunta del proyecto como PDF/PPTX/PNG, ni actualización automática de las imágenes insertadas, eliminación de fondo o filtros fotográficos.
- El límite de almacenamiento real depende del navegador; evita duplicar numerosas páginas con imágenes de gran tamaño. Las versiones anteriores a 0.14 solo entienden la primera página; no edites este proyecto desde una versión antigua.

## Editor profesional 2.0
- Hojas verticales: abre la nueva pestaña en una nota. Se calcula la distribución inicial por bloques, sin repetir el título. Cada hoja es editable; añade hojas, usa negrita, cursiva, subrayado y viñetas. **Guardar hojas** incorpora los cambios y saltos explícitos al mismo apunte y conserva una versión previa. Cerrar sin guardar descarta el borrador (con aviso si hay cambios). Si abres y guardas sin editar, el HTML no se modifica. Si un bloque excede la altura, se muestra aviso; mueve o divide contenido manualmente. No hay flujo automático entre hojas mientras escribes ni editor completo de Word dentro del diálogo. La vista de impresión anterior sigue disponible en Vista.
- Referencias: índice de encabezados regenerable (sin números de página ni enlaces internos); ecuaciones editables con Unicode, fracciones, potencias, subíndices y raíces; notas numeradas al final del documento, no al pie de cada página. Bibliografía de formato básico APA/Vancouver con datos introducidos manualmente; no hay validación de DOI ni citas automáticas.
- Disposición: bloques de texto en dos o tres columnas, y marca de agua textual en vista vertical e impresión de esa vista. Encabezado/pie y numeración anteriores permanecen.
- Insertar > Editar tabla: alternar la fila entre celdas normales y encabezados; ajustar tabla al 100% del ancho. Se preservan las herramientas anteriores de filas, columnas y celdas.
- Las ecuaciones, índice, notas y columnas se guardan como HTML de la nota. Algunas operaciones estructurales guardan una copia en Historial antes de modificar el contenido. No se promete compatibilidad total de ecuaciones/columnas/estilos nuevos con DOCX o Markdown; la marca de agua no se exporta a DOCX. Se mantienen las exportaciones anteriores. La impresión PDF utiliza el navegador y no fue validada físicamente.

## Activar Kairumi en Mac (opcional)
1. Instala Ollama desde https://ollama.com/ y ejecútalo. Si usas la instalación CLI, inicia `ollama serve` en otra terminal cuando no esté ya activo. Usa un modelo descargado localmente, no un modelo cloud/remoto; para garantizar que la inferencia se queda en tu equipo, mantén Ollama en modo local sin acceso a servicios remotos. No expongas su puerto a la red.
2. Ejemplo de modelo compacto: `ollama pull qwen2.5:3b` (requiere internet para descargarlo inicialmente, espacio y RAM disponibles). Comprueba el nombre con `ollama list`. Es una sugerencia, no una selección de modelo ya verificada en esta entrega. La calidad de los resultados depende del modelo.
3. Detén el servidor Kundari anterior y, dentro del proyecto, ejecuta:

```bash
KAIRUMI_MODEL=qwen2.5:3b npm start
```

4. Abre `http://127.0.0.1:4173/`, selecciona Kairumi en el menú o desde Kiremi y realiza una consulta de prueba. El estado «Configurado» indica que se ha definido el nombre del modelo, no que Ollama haya respondido. Si hay error, revisa que Ollama esté en ejecución y el modelo descargado. Para desactivar la IA, reinicia Kundari sin KAIRUMI_MODEL. En Windows PowerShell puedes usar `$env:KAIRUMI_MODEL='qwen2.5:3b'; npm start` y luego `Remove-Item Env:KAIRUMI_MODEL` para retirar la variable.

## Herramientas
- Consultas de una sola interacción, resúmenes, explicación y guías. Selecciona un apunte, transcripción o pega texto. Revisa y modifica el texto que se enviará. Puedes guardar la respuesta como **nota nueva** (texto plano con párrafos) o copiarla. Nunca reemplaza el apunte original.
- Flashcards y preguntas de opción múltiple con explicación: pide entre 1 y 20, comprueba la salida en vista previa y guarda en Estudio. Puedes asignar materia; si seleccionaste un apunte, se vincula su ID. La IA puede devolver menos elementos, errores de formato o respuestas incorrectas. No se añaden materiales sin pulsar Guardar material revisado. Puedes corregir las tarjetas y preguntas posteriormente en Estudio.
- Kiremi conserva sus mascotas y extracción local de ideas sin IA; tiene un enlace al espacio Kairumi. No se modifica su animación ni comportamiento.

## Privacidad y límites
El servidor Kundari solo llama a `http://127.0.0.1:11434/api/chat`, sin claves comerciales, destinos configurables ni descargas automáticas. Se envía el texto visible y la pregunta, no todos los documentos. La API piloto solo se habilita al escuchar en loopback, verifica Host/Origin, aplica un límite de tamaño, una solicitud a la vez y timeout de 180 segundos; no es una auditoría de seguridad. La privacidad final depende de la configuración de Ollama y del modelo que selecciones. No incluyas información clínica identificable, y no uses respuestas como única fuente clínica. No hay cobros de API dentro de Kundari; el uso local consume almacenamiento, memoria, electricidad y recursos de tu equipo.

Límite de entrada 24 000 caracteres y pregunta 2 000; contexto configurado en 8192 tokens y salida máxima 4096 tokens (el modelo puede tener otros límites). Divide documentos largos en secciones; algunos textos pueden superar su contexto aunque cumplan el límite de caracteres. No hay conversación multivuelta, búsqueda web, análisis directo de imágenes/PDF/audio, OCR, recuperación semántica de toda la biblioteca, procesamiento en segundo plano ni motor comercial en nube. Puedes usar texto de PDFs o documentos importados a notas; para audio, utiliza transcripciones existentes. La respuesta solo se conserva si la guardas; cancelar la espera no garantiza detener la inferencia de Ollama. La IA no es un modelo entrenado por Kundari: Kairumi es la capa de integración educativa sobre un modelo externo local.

## Pruebas y pendientes
`npm run check`, `npm test` (183/183), `python tests/ink_isolated.py`, `python tests/notebook_isolated.py`, `python tests/library2_isolated.py`. Las pruebas aisladas usan Chromium con almacenamiento simulado. Ver PRUEBAS-v0.15.md. El lanzamiento comercial sigue condicionado a seguridad, infraestructura, pagos y validación. Próxima etapa: v0.16 Productividad y documentos inteligentes.
