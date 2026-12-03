# Kundari 0.99.26 · Pegado inteligente y edición

Base: 0.99.25. Actualización acumulativa del mismo proyecto, sin modificar credenciales, membresías ni configuración de servicios externos.

## Editor
- Borrar formato en la barra compacta y en el menú de selección. Elimina los estilos de texto de la selección o del párrafo actual cuando es compatible. En el título principal vuelve a un estilo normal de 16 px sin negrita, cursiva, subrayado ni tachado; conserva el nombre del apunte. El botón Texto también permite quitar el estilo de encabezado del título principal. Se conservan las estructuras (p. ej. tablas); no es un borrado de contenido.
- Corrección de la selección al regresar de la barra al editor y del estado visual de los botones. Atajos de negrita, cursiva y subrayado en el título.

## Pegado e importación
- Menú de pegado con formato original, adaptación al apunte, reconstrucción local y texto simple; vista previa y preferencia predeterminada en Ajustes. Texto simple no abre menú.
- Interpretación de HTML y Markdown, tablas, celdas combinadas, estilos permitidos y listas. KaTeX local con salida MathML y editor de fórmula al hacer doble clic.
- Imágenes rasterizadas o incrustadas; conversión de SVG sanitizado a PNG. Descarga externa HTTPS opcional con consentimiento, sujeta a CORS y accesibilidad. Marcadores recuperables manualmente cuando falla. Límites: 5 MB por imagen, 15 MB de recursos por operación, 50 MB de archivo importado. No se ejecutan scripts importados.
- Importación editable HTML, Markdown, TXT, DOCX, PPTX y paquetes ZIP HTML con imágenes; PDF y RTF como documentos de consulta, no conversión editable completa. Se conserva el sistema de archivos existente.
- Bloques nativos compatibles y desplegables; controles externos sin datos compatibles se conservan como contenido visible identificado, no se ejecuta código ajeno. Reconstrucción local, no llamada a Kairumi en la nube. No hay reproducción garantizada de widgets privados de ChatGPT, estilos no incluidos en portapapeles o comportamientos propietarios.
- Ejemplo HTML de estado de choque con cuatro esquemas vectoriales originales, tabla, columnas, fórmulas y calculadora nativa. Los esquemas son educativos, no imágenes clínicas diagnósticas.

## Auditoría y límites
- Pruebas Node y verificación sintáctica, además de pruebas Chromium aisladas con almacenamiento y cuenta simulados: pegado HTML/Markdown sintético, celdas combinadas, SVG convertido, imagen externa fallida y marcador, saneamiento de eventos, fórmulas editables, reapertura, importación del ejemplo, bloque nativo, alternancia de estilos del título y cuerpo, borrado de formato y encabezado sin eliminar tabla.
- No se ha probado portapapeles real de cada plataforma externa, descarga CORS real, persistencia remota, sincronización entre dispositivos, Safari/iPad/iPhone/Android físicos, rendimiento de notas muy largas ni fidelidad de cada exportador. Los estilos complejos de CSS, RTF editable, OCR/PDF editable, recuperación exacta de widgets propietarios, RTF del portapapeles y reconstrucción con IA remota quedan pendientes. Las pruebas locales no garantizan esas funciones. El borrado de estilo de bloque usa también cambios DOM; historial de deshacer completo para esos cambios queda pendiente de comprobar.
