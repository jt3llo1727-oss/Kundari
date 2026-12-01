# v0.35.4 · Kiremi Motion Studio
Base acumulativa: Kundari-v0.35.3. Mismo origen http://127.0.0.1:4173/; no cambia almacenamiento ni modelo de IA.

## Mejoras
- Secuencias 2D revisadas por especie: entradas/salidas con pose de reposo, despertar desde la última pose de sueño y ritmos de caminata diferenciados.
- Pausa conserva el fotograma y la respiración; reanudar continúa en lugar de empezar de nuevo. No se contabilizan los intervalos de pausa. Reposos más largos y respuestas a contacto sin interrumpir bruscamente el sueño.
- Panel Mi Kiremi muestra el estado de la reproducción. Mantiene el estilo Natural Motion 0.35.3 como alternativa, así como todos los estilos anteriores.
- Los cuatro atlas transparentes se conservan sin modificación; el motor no inventa fotogramas ni mezcla siluetas.

## Pruebas
- `npm test`: 450/450.
- `npm run check`: correcto.
- `python tests/kiremi-motion354_browser.py`: cuatro atlas reales cargados, transparencia, congelación de píxeles de la vista previa y reanudación del movimiento en Chromium aislado.

## Límites
No es un modelo 3D articulado, ni una nueva colección de dibujos. Solo cuatro cuadros de marcha por especie; no se certifica la anatomía ni la naturalidad de todas las transiciones. La marcha permanece experimental y no se activa el desplazamiento autónomo en Motion Studio. No se han probado Safari, iPad o la interfaz completa. Para alcanzar la calidad objetivo hacen falta rigs 3D o animaciones específicamente producidas y verificadas por especie, con accesorios separados.
