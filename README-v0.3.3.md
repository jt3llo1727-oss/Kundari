# KUNDARI · v0.3.3 — Espacio de escritura
**Tu mente, tus reglas.**

Proyecto completo acumulativo sobre v0.3.2. Aplicación web progresiva local (HTML/CSS/JavaScript, servidor Node.js). No requiere instalar dependencias ni contratar servidores.

## Actualizar en Mac
1. En la versión anterior, Ajustes → Exportar copia de seguridad. Conserva el JSON y la carpeta anterior.
2. Detén el servidor anterior en VS Code con Control + C.
3. Descomprime Kundari-v0.3.3.zip en Finder. Arrastra la carpeta Kundari-v0.3.3 a VS Code.
4. Terminal → New Terminal. Ejecuta `npm start` (Node.js 18+).
5. En el mismo navegador y perfil, abre http://127.0.0.1:4173/ y recarga con Cmd+R. Comprueba v0.3.3 en Ajustes. Si sigue mostrando la versión vieja, recarga nuevamente con conexión local al servidor. No borres los datos del sitio.
6. El esquema y nombre de IndexedDB no cambian. Si no aparecen tus datos, comprueba que usas la misma dirección y navegador. Solo si es necesario, restaura el respaldo desde Ajustes (restaurar sustituye los datos actuales).

## Novedades de v0.3.3
- Superior: barra compacta por categorías; solo se muestran las herramientas de la categoría activa. Desliza horizontalmente si no caben.
- Lateral: inspector de herramientas a la derecha. En pantallas estrechas se muestra encima del documento para no comprimirlo. El modo paginado conserva el tamaño del papel y puede requerir desplazamiento horizontal.
- Ocultar: esconde herramientas; el selector permanece visible para recuperarlas.
- Enfoque: oculta navegación general y panel auxiliar de Kiremi en el editor; pulsa Enfoque de nuevo para volver. Puedes combinarlo con cualquiera de las tres ubicaciones.
- La ubicación, categoría y modo enfoque se guardan en el perfil local. Cambiar entre ellos no vuelve a crear el documento editable ni reinicia su selección. El panel auxiliar de Kiremi empieza cerrado en notas sin preferencia previa; se abre con su pestaña.
- No se cambia el motor de paginación, las mascotas ni el esquema de almacenamiento. Se mantienen todas las herramientas existentes.

## Novedades de v0.3.2
La barra del editor agrupa todas las herramientas existentes en Texto, Párrafo, Historial, Insertar y Documento. Alineación, listas y sangrías usan iconos con descripciones accesibles; los modos del editor tienen iconos y texto. La biblioteca tipográfica se abre con el botón Aa (Biblioteca tipográfica). En pantallas pequeñas los grupos se acomodan en varias filas. No se modificó el motor de edición ni el almacenamiento.

## Novedades de v0.3.1
En el editor, abre Fuente para escoger un alias o Aa Biblioteca para buscar, filtrar por estilo, marcar favoritas, cambiar el texto de muestra, tamaño y tinta, y aplicar al texto seleccionado. También está disponible desde Diseño → Explorar fuentes.
- 18 alias editoriales inspirados en latín, griego, náhuatl y mazateco. No son familias tipográficas originales de Kundari; se muestra la familia técnica en la ficha. Las fuentes del sistema dependen de la instalación del dispositivo. No se distribuyen archivos tipográficos de terceros; cuando una familia no está instalada se utiliza una alternativa genérica. Los nombres editoriales no implican que la fuente admita todos los caracteres de la lengua.
- Importa archivos TTF u OTF propios (máximo 5 MB por archivo), con autorización de su licencia. Se registran localmente con FontFace y se incluyen en el respaldo JSON como datos de la cuenta local. No se incrustan en DOCX ni HTML. Al abrir esos formatos fuera de Kundari, las fuentes pueden sustituirse. Evita compartir respaldos que contengan fuentes cuya licencia no lo permita.
- Los favoritos se guardan en el mismo estado local. No se cambia el nombre de la base de datos ni los documentos existentes. La importación remota y un catálogo de fuentes descargables quedan pendientes.
- Referencias lingüísticas: Gran Diccionario Náhuatl, UNAM (https://gdn.iib.unam.mx/); material de alfabetización mazateca del INALI (https://site.inali.gob.mx/INALIDhuchlab/assets/files/norma_mazateca.pdf), donde figuran noxú (flor) y én (palabra, idioma). Las grafías pueden variar regionalmente. Las demás denominaciones son alias editoriales, no atribuciones a los autores tipográficos.

## Editor
- Continuo: edición enriquecida. Paginado: un único documento editable que fluye automáticamente en hojas consecutivas, mediante fragmentación CSS. Desplaza horizontalmente el área de papel para pasar de hoja. Configurar hoja: A4, carta, oficio, orientación y márgenes.
- Formato: más fuentes del sistema (si están instaladas), tamaños, colores, resaltador, superíndice, subíndice, listas, alineación, sangrías, interlineado de párrafo, enlaces, deshacer/rehacer del navegador.
- + Bloque: recuadros, dos columnas, separadores, listas de verificación de texto, cadenas horizontales. Índice: navegación por títulos. Salto de página manual.
- Tabla: insertar. Editar tabla: coloca el cursor en una celda; agregar/eliminar fila o columna en tablas regulares, combinar a la derecha, descombinar, colores. Operaciones estructurales restringidas cuando hay celdas combinadas.
- Imagen: importar. Haz clic sobre una imagen y usa Editar imagen (ancho, giro, ajuste lateral) o Recortar (porcentaje de cada borde, convierte a PNG). No es todavía un editor de capas libre.
- Fórmula: expresión Unicode editable, no motor LaTeX. Usa super/subíndices.
- Mano alzada: lienzo de dibujo con pluma, marcador, borrador, grosor, color y deshacer hasta 15 trazos. Los dispositivos compatibles pueden aportar presión. Se inserta como PNG, no como trazos vectoriales reeditables. Apple Pencil nativo pendiente.
- Exportar: HTML, TXT, DOCX básico (títulos, estilos de texto, tablas, imágenes PNG/JPEG/GIF; diseños de columnas, flotación y otros estilos se simplifican; WebP no se exporta), y PDF por impresión con tamaño y margen configurados. No garantiza fidelidad visual perfecta en Word/PDF.
- Kiremi: corrección del cambio de mascota sin recargar. Se mantienen los cuatro animales y sus secuencias anteriores. No se han añadido nuevas animaciones.

## Límites
El modo paginado es una implementación inicial con columnas CSS editables, no un motor de composición completo de Word: el flujo, la selección y el conteo pueden variar según navegador y elementos que no caben en una hoja. Desplazamiento horizontal, no pila vertical. La exportación PDF usa el motor de impresión, por lo que la distribución puede diferir. La prueba en Safari real está pendiente. No hay cuentas remotas, IA generativa conectada, transcripción automática, sincronización ni compras. Las notas y archivos son locales; realiza respaldos frecuentes. Los dibujos se insertan como imágenes y las fórmulas son texto, no ecuaciones LaTeX. No se certifica compatibilidad nativa de iPad/iPhone. 

## Desarrollo
`npm run check` verifica sintaxis; `npm test` ejecuta pruebas unitarias. `python tests/editor_isolated.py` (Playwright y Chromium) prueba DOM aislado con persistencia simulada. `tests/browser_smoke.py` es una prueba de servidor que requiere acceso del navegador al origen local. Consulta PRUEBAS.md y ROADMAP.md. La documentación anterior está en README-v0.2.9.md.
