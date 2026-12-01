# Kundari v0.36.6 · Kiremi Motion & Navigation

Base acumulativa: Kundari v0.36.5. Puerto predeterminado 4173; no se cambia la estructura de almacenamiento.

- Recuperación del desplazamiento en las mascotas con arte Redesign; el código anterior excluía este modo de la caminata. Las cuatro especies conservan sus atlas actuales. La fase de caminata depende de la distancia recorrida; los reposos, ajustes de energía, modo fijo/oculto y movimiento reducido se conservan. Se corrige la falsa pausa al empezar en un extremo.
- Carril horizontal por encima de los controles visibles, incluidos barra inferior, lanzador de Kiremi y minirreproductor. Se conserva la opción de saltos y escalada, reutilizando poses existentes; no se introducen atlas de salto nuevos.
- Barra inferior continua de ancho completo con los 16 módulos, búsqueda y menú de acceso a herramientas/cuadernos. Adaptación en varias filas para pantallas estrechas; en móvil iconos con etiquetas accesibles. El Dock flotante permanece seleccionable. El lanzador se posiciona por encima de la altura real de la barra; el minirreproductor se eleva cuando está activo.
- Se conserva la tipografía y la sección Audios de v0.36.5, las preferencias previas y los demás módulos.

## Comprobación
- npm run check: aprobado.
- npm test: 491/491 aprobadas. Se actualizaron las expectativas antiguas que exigían inmovilidad y el número de caché.
- Chromium aislado con módulos reales, atlas reales y almacenamiento simulado: cuatro mascotas cambian coordenadas y fotogramas al caminar; barra continua a 1440x1050 y 390x844, 17 accesos visibles (16 módulos y búsqueda) sin desbordamiento; Dock a 1440x1050; lanzador por encima de ambos. Sin errores JS durante la prueba. No se comprobó Safari ni dispositivos físicos, los saltos/escalada completos, ni toda combinación de preferencias. No se modificó el arte de Cerbero.

## Ejecución
npm i
KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start
http://127.0.0.1:4173/
