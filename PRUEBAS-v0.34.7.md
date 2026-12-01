# Kundari v0.34.7 — Kiremi Life (paquete 03)
Base acumulativa: Kundari v0.34.5, puerto 4173 y espacio de almacenamiento kundari-local-v1 sin cambios. Respaldar antes de actualizar.

## Novedades
- Hurón, mapache, camaleón y triceratops: 12 fotogramas 2D por especie recortados de las referencias animadas del proyecto, con transparencia y retrato local. Marcha sincronizada con distancia recorrida y velocidades específicas; pausas, espejo de dirección y pose de reposo. El estilo no dispone de animaciones propias de salto, escalada ni sueño.
- En Kiremi > Mi mascota, estilo Kiremi Life o Clásico, prueba de marcha voluntaria y respeto a reducir movimiento. Clásico mantiene sus recursos, Cerbero y opciones de accesorios/colores anteriores. Las imágenes nuevas contienen bufanda y mochila dibujadas; no son accesorios separables. El selector de accesorios y color clásico está desactivado al utilizar el estilo Life. Se conservan preferencias de compañía y visibilidad. El widget sigue siendo interno a la app.
- No se desarrollaron modelos GLB, rigging 3D, recoloreado por materiales ni animaciones independientes de ojos, respiración o sueño. Los recortes tienen imperfecciones en bordes, oclusiones y partes cortadas por el encuadre original; el ciclo no pretende ser una simulación anatómica exacta.

## Verificación
- `npm test`: 423 pruebas aprobadas; `npm run check`: sin errores de sintaxis.
- `python tests/kiremi-life347_browser.py`: Chromium aislado, prueba de los cuatro atlas reales y cambio de fotograma de caminata a reposo. La captura es del banco de prueba, no de la pantalla completa de Kundari. Navegación completa al origen de prueba bloqueada por el entorno. No se verificó de extremo a extremo la interacción de la nueva pantalla, persistencia real, Safari/iPad ni los widgets nativos.
- Los recursos se incluyeron en el manifiesto de caché; la instalación real de service worker queda pendiente de comprobación.
