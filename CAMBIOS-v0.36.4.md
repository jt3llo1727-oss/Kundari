# Kundari v0.36.4 · Audio Studio
Base acumulativa: v0.36.3. Puerto 4173 y esquema de almacenamiento local conservados.

## Cambios
- Creador de materias: diseño aprobado, pestañas de ancho completo, vista previa sin panel adicional, nombre editorial, controles compactos. Todas las pestañas conservan sus herramientas.
- Audios: biblioteca con filtros, búsqueda por transcripción, favoritos, orden y formas de onda reales cuando son decodificables.
- Carpetas/subcarpetas de audio con color, símbolo, tipografía, vista lista/cuadrícula, vínculo opcional a una colección, selección múltiple y movimiento sin duplicar archivos. Al eliminar una carpeta se conservan sus audios y subcarpetas.
- Grabación e importación en carpeta, reproducción consecutiva de la selección de carpeta, minirreproductor persistente dentro de la aplicación. Cierra el reproductor completo con Minimizar para seguir escuchando.
- Ejemplo de audio de bienvenida con transcripción en su propia carpeta, si se carga el contenido de ejemplo en Mi biblioteca.
- Reproductor y transcripciones con presentación renovada; se conservan marcadores, bucle A–B, recorte, exportación y Whisper opcional.

## Verificación
484 pruebas automatizadas aprobadas, comprobación de sintaxis aprobada. Chromium aislado con almacenamiento simulado: onboarding y recarga de ejemplos, guardado de tipografía, creación de carpeta y subcarpeta, reproducción WAV, navegación con audio activo y minimizar/abrir reproductor sin detenerlo. No se verificó micrófono físico, Safari/iPad, transcripción Whisper ni todas las combinaciones de pantalla, formatos y almacenamiento real. Formas de onda pequeñas solo para archivos compatibles de hasta 12 MB (hasta 16 visibles); no se inventan formas de onda. El minirreproductor persiste dentro de la sesión web, no se promete reproducción al cerrar la página. Los audios antiguos sin metadato de origen se muestran como importados.

## Ejecutar
npm i
KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start
http://127.0.0.1:4173/
