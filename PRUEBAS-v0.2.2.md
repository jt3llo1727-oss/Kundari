# Kundari v0.2.2 · Kiremi en movimiento

## Resultados de esta entrega
- `npm run check`: correcto (app, módulo de movimiento y servidor).
- `npm test`: 18 de 18 pruebas aprobadas (13 existentes, 5 nuevas: preferencias compatibles con perfiles antiguos, límites de tamaño, desplazamiento y giros, límites de escritorio/móvil, recurso offline).
- Servidor Node local: respuesta HTTP 200 para el módulo de movimiento; comprobación de recursos del manifiesto y caché realizada.
- Prueba de interfaz `tests/motion_browser.py`: Chromium inició, pero bloqueó la navegación local con `ERR_BLOCKED_BY_ADMINISTRATOR`. No se ejecutaron sus comprobaciones de interacción, guardado y diseño. Se incluye el script para repetirlo en un entorno autorizado. No probado en Safari ni en iPad/iPhone.
- Se conservan el puerto por defecto, el nombre de IndexedDB y el esquema de almacenamiento de versiones anteriores. Exportar respaldo antes de actualizar. El modo/tamaño se añaden al perfil sin cambiar su versión de esquema. No se ha probado una migración real en Safari.

## Prueba manual en Mac
1. Exporta respaldo en Ajustes. Detén la versión anterior, abre esta carpeta y ejecuta `npm start`. Recarga Safari en la misma URL.
2. En Kiremi selecciona Hurón, Cerbero o Camaleón y elige caminar libremente. Observa el recorrido, las pausas y el giro.
3. Toca la mascota para ver un saludo, pausa y arrastra; cambia tamaño y ocúltala. Prueba el modo sin mascota.
4. Abre una nota, escribe y comprueba que el personaje se detenga mientras editas. Sal de la nota y recárgala; comprueba guardado y preferencias.
5. Revisa que la mascota no aparezca en diálogos ni impresiones y que no tape controles esenciales. En caso de interferencia, fija, reduce u oculta la mascota.

## Alcance
El movimiento traslada y balancea PNG completos, no articula patas por fotogramas. No se incluye voz, IA generativa, accesorios independientes ni sueño/lectura animados. Funciones previas conservadas en el código.
