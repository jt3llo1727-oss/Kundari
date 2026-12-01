# Kundari v0.28.39 · Professional Documents Studio

Base acumulativa: v0.28.36. No se modifica la estructura de los cuadernos, las plantillas oficiales ni las mascotas. Acceso local: `http://127.0.0.1:4173/`.

## Acceso
Apunte → Documento y exportación → Documento profesional. También disponible en Editor avanzado y las herramientas de Página, Referencias y Revisar.

## Implementación
- Estilo maestro por apunte, con aplicación explícita a párrafos y títulos normales existentes, sin tocar bloques especiales. Guarda una instantánea antes de aplicar.
- Formato del párrafo seleccionado: alineación, interlineado, espacios antes/después, sangría izquierda/derecha y primera línea en puntos.
- Nueva sección: encabezado con salto opcional para las modalidades paginadas; en continua se agrega un encabezado sin salto. Sin cambios de geometría por sección.
- Referencias locales por apunte, citas APA/Vancouver básicas y bibliografía generada de datos ingresados por el usuario.
- Comentarios locales con selección textual y resolución/reapertura. Sin colaboración ni control de cambios.
- Numeración inicial y posición en vista previa y Word. Exportación DOCX de espaciado y sangrías. La vista previa conserva paginación por bloque.
- Historial: incorpora configuración de documento, hoja e impresión en las nuevas instantáneas. Conserva herramientas anteriores.

## Pruebas ejecutadas
`npm run check` aprobado; `npm test`: 303/303. Chromium con módulos reales de la aplicación y almacenamiento simulado: aplicación y persistencia de formato, comentarios, referencias, bibliografía, numeración de vista previa, inspección del XML DOCX (numeración y sangrías), secciones continuas y verticales. Repetible con `python tests/document39_browser.py` en un entorno con Playwright y Chromium en `/usr/bin/chromium`.

## Límites
Estilos maestros de aplicación explícita, no estilos vinculados en vivo a todos los párrafos nuevos. Los comentarios guardan la cita textual, no un anclaje dinámico. APA/Vancouver son formatos básicos manuales. No hay secciones Word con márgenes independientes ni saltos de columna nuevos; se conserva la herramienta anterior de columnas. El modo vertical sigue usando saltos manuales; el lienzo libre sigue siendo una región editable. Sin pruebas en Safari, IndexedDB real, Word de escritorio, PDF final ni dispositivos físicos. Los diseños complejos pueden simplificarse al exportar a DOCX. Pendientes anteriores (OCR, audio sincronizado y bloques sincronizados) no se consideran terminados.
