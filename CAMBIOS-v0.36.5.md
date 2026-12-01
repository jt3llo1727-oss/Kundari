# Kundari v0.36.5 · Audio & Typography
Base acumulativa: v0.36.4. Puerto 4173 sin cambios.
- Tipografía: lista compacta con el nombre real de la materia, búsqueda, categorías, favoritos, fuente, tamaño, grosor, espaciado y alineación. Se conservan General y las demás pestañas.
- Audios: grabadora permanente a la izquierda, biblioteca, carpetas, filtros, búsqueda y audios a la derecha. En móvil se apilan. Selección de carpeta de destino para grabaciones e importaciones; medidor del micrófono cuando se graba. Se conserva el reproductor persistente y la transcripción existente.
- 487 pruebas Node y comprobación de sintaxis aprobadas. Chromium aislado con datos simulados: selección de fuente, espaciado guardado, navegación de carpetas, búsqueda y adaptación móvil. No se probó micrófono real, Safari, Whisper ni almacenamiento real. La grabación usa el micrófono predeterminado; la transcripción se inicia desde el audio guardado, no automáticamente.
- Ejecutar npm i y KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start.
