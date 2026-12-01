# Kundari v0.37.4 · Companion Experience
Paquete 04 acumulativo sobre v0.37.2. Conserva puerto 4173, datos locales, los cinco compañeros y hábitats previos.

## Cambios
- Sección Kiremi en cuatro pestañas: Mi mundo, Mi mascota, Widgets y Estudia conmigo.
- Widget de Inicio en cuatro tamaños: pequeño, mediano, grande y extra grande. El tamaño adicional es exclusivo de Kiremi.
- Unificación de selección y tamaños entre Widget Studio y ajustes Kiremi. Se conservan los demás widgets y se normalizan preferencias antiguas.
- Fondos configurables, nombre, mensajes, pendientes del día, animación opcional y accesos rápidos. Vista previa funcional. El tamaño extra grande ofrece una escena simplificada del hábitat y controles de interacción.
- Modo Solo widget, compañía fija, libre, solo hábitat y oculto; modo tranquilo, oculto o habitual durante sesiones de concentración, integrado con el temporizador existente.
- Se cancela la animación del widget y del hábitat al abandonar la pantalla; se reduce el ritmo de dibujo y se respeta el ajuste de movimiento reducido del sistema.

## Verificación y alcance
- npm run check: correcto. npm test: 506/506 pruebas. Chromium aislado con almacenamiento simulado y recursos reales incrustados: selección extra grande, fondo, caricia, juego, descanso, Inicio, presencia Solo widget y concentración sin desplazamiento, adaptación a 390 px.
- Sigue siendo una aplicación web local. Los widgets nativos de iOS/iPadOS/macOS, animaciones articuladas 3D, accesorios como prendas, escenarios artísticos detallados y renovación gráfica completa de las otras mascotas requieren trabajo adicional. No se verificó Safari, dispositivos físicos, persistencia IndexedDB real ni sesiones prolongadas. Estudia conmigo aquí enlaza herramientas existentes; el tutor oral contextual avanzado y las demás funciones estrella siguen pendientes.

## Inicio
npm i
KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start
http://127.0.0.1:4173/
