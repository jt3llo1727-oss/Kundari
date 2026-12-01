# Kundari v0.33.5 — Premium Interface Studio

Actualización acumulativa desde v0.33. Mantiene la base local, el editor, las herramientas, la identidad visual y los módulos de IA y mascotas. No requiere migración de datos. Respaldar antes de actualizar y cerrar otras pestañas de la aplicación para activar la caché nueva.

## Cambios
- Buscador local: espacios, carpetas, temas, cuadernos, apuntes, archivos, audio y pendientes de agenda. Búsqueda sin acentos, filtros, coincidencias de varias palabras, ranking por título/contexto/contenido y máximo de 50 resultados. Ctrl/⌘ K, flechas, Enter y Escape. Los archivos se buscan por nombre, tipo y vínculos, no por contenido de PDF; los audios por nombre y ubicación. Los pendientes muestran su ficha y acceso a Agenda.
- Barra lateral: espacios debajo de Inicio, desplazamiento único sin recortar el menú, resaltado de selección, selector visual de tres modalidades y ancho ajustable en vista completa. Se retiró el selector redundante del pie, sin retirar sus opciones.
- Tarjetas de espacios: miniatura de texto real del apunte, sin interpretar HTML; imagen local cuando el tipo está soportado y el blob es legible; etiqueta de formato para demás archivos. No es una representación exacta del documento ni miniatura PDF. Portadas de cuadernos y mosaico preservados.
- Menú de creación: opciones existentes con iconos y descripción breve, contexto de destino explícito. Estados vacíos de espacios con acción útil.
- Ajustes: densidad visual, controles de barra lateral y contraste de los nuevos selectores. Resaltado discreto de controles activos y estado de guardado. Ajuste de la selección del visor de plantillas al tema activo.
- Caché versionada 0.33.5, incluye interface335.js.

## Comprobaciones
- `npm run check`: aprobado.
- `npm test`: 390/390 (386 anteriores y 4 nuevas).
- `python tests/interface335_browser.py`: aprobado en Chromium con importación local de módulos y almacenamiento simulado. Comprueba miniatura de texto y de imagen, búsqueda y filtros, apertura con Enter, opciones del menú de creación, cambios de barra lateral, densidad y visor en 390x844. Usa datos de prueba; no hay datos del usuario en las capturas. El navegador de esta prueba no es Safari ni un dispositivo físico.

## Límites
- Las miniaturas de PDF/Word/presentaciones no renderizan la primera página. La búsqueda no indexa documentos importados ni transcripciones.
- Se preserva el editor aprobado; no se implementaron una nueva barra flotante de selección ni redimensionamiento de todos los paneles. No se realizó una revisión exhaustiva de contraste y responsive de todos los módulos, ni validación de Safari/iPad/iPhone/IndexedDB real. No se modificaron Kairumi, Kiremi, pagos, nube ni mascotas.
- No se certifica estabilidad comercial. Las pruebas previas de almacenamiento real siguen pendientes.
