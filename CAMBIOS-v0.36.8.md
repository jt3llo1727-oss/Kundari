# Kundari v0.36.8 · Kiremi Motion & Life
Paquete acumulativo 01 sobre Kundari v0.36.6 (incluye las correcciones 0.36.7 y 0.36.8).

## Cambios
- Recorrido libre bidimensional de las cinco mascotas, usando rutas seguras y desvíos alrededor de los controles fijos, no solo una franja horizontal.
- Velocidad, distancia de paso y pausas por especie. Se conservan los atlas existentes y sus estilos anteriores opcionales.
- Saltos para las especies compatibles y escalada de borde para hurón, mapache y camaleón, según espacio disponible y preferencias. Las trayectorias se verifican contra los obstáculos antes y durante el desplazamiento.
- Descanso, despertar y reacción al tocar; los cuatro atlas modernos utilizan sus poses de descanso y gestos existentes. Cerbero mantiene su arte anterior: caminata, salto de tres poses, respiración y saludo con movimiento de la silueta, sin nuevas poses anatómicas de descanso.
- Dock flotante: botón de Kiremi en la esquina inferior derecha cuando hay espacio; si un Dock estrecho lo cubriría, se eleva. Barra continua conserva su posición segura.
- Conserva Tipografía, Audios, carpetas, widgets, almacenamiento, puerto 4173 y restantes módulos.

## Pruebas
- `npm run check` y `npm test`: 496 pruebas aprobadas.
- `python tests/motion368_isolated.py`: Chromium aislado con almacenamiento simulado, cinco mascotas desplazándose y cambiando fotogramas, navegación escritorio y móvil y Dock sin superposición a 1440 px.
- La prueba de navegador verifica la caminata, no todas las secuencias largas de reposo o escalada. Safari, dispositivos físicos y persistencia real pendientes.

## Límites del paquete
El arte de Cerbero y los nuevos atlas específicos de todas las especies corresponden al paquete 02. Esta entrega utiliza sprites 2D existentes; los saltos/trepadas reutilizan poses disponibles. No hay rig 3D ni animación independiente de cabezas/ojos. Los widgets nativos no se incluyen. No se cambia la URL base.

## Ejecutar
Detén el servidor anterior, descomprime el proyecto, ejecuta `npm i` y `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`. Abre http://127.0.0.1:4173/ y conserva los datos del navegador.
