# Kundari 0.99.28 — Fidelidad de apuntes HTML

Base: 0.99.27; se ofrece además parche acumulativo desde 0.99.26. Conserva la aplicación, almacenamiento y sincronización existentes.

- Recupera SVG incrustados en data:image/svg+xml;base64, valida XML, elimina elementos/atributos no compatibles y convierte a PNG sin ejecutar scripts. Mantiene tamaño y texto alternativo de la imagen. No recupera edición vectorial.
- Mantiene las tablas de presentación, tipografía de celdas, texto pequeño y colores heredados. En nuevos apuntes HTML con h1, usa ese encabezado como nombre de biblioteca y oculta el título adicional en la hoja. No modifica notas anteriores.
- Conserva el historial y las herramientas de 0.99.27. No se incluyen archivos personales de estudio en el repositorio.
- Pruebas con HTML reales: Glasgow, 5 imágenes y 3 tablas; Soluciones intravenosas, 12 imágenes y 19 tablas. Comprueba texto completo, imágenes decodificadas y tablas de presentación, con Chromium aislado y almacenamiento simulado.
- No se promete igualdad píxel a píxel: el ancho de hoja es distinto, el CSS compatible se integra al editor, los SVG quedan como imágenes y el portapapeles de terceros puede omitir recursos o interactividad. Pendiente Safari/iPhone y sincronización real; los HTML de prueba no contienen scripts ni calculadoras interactivas. El menú superpuesto de la captura anterior sigue pendiente de una corrección específica.
