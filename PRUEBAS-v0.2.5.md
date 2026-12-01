# Kundari v0.2.5 — Pruebas y límites

- `npm test`: 32 pruebas aprobadas, 0 fallos. Incluye cuatro apoyos independientes del hurón, continuidad de la marcha y compensación de desplazamiento de la pata apoyada para anchos 64, 100 y 144 px; incluye marcha, salto y descanso de Cerbero y camaleón. Son pruebas de lógica, no validación biomecánica.
- `npm run check`: sintaxis correcta de los módulos y servidor.
- Render aislado de los tres SVG con Chromium: se verificaron cuatro patas y cambios de geometría. GIF de 49 fotogramas del hurón, ampliado, generado desde el módulo real.
- Prueba de navegación completa con Chromium no completada: falló la apertura de la página local en este entorno. Falta probar interacción y aspecto a tamaño real en Safari.
- El hurón tiene una marcha lateral de cuatro tiempos, con apoyo sincronizado con distancia de avance, patas cortas, cuerpo alargado, inclinación sutil y cabeza reducida. Es un modelo vectorial estilizado, no una reproducción anatómica exacta ni una animación del retrato original. La transición entre estados y los ascensos por bordes pueden requerir más refinamiento.
- Cerbero y camaleón pasan de imagen estática a modelos articulados propios. Se conservan los retratos aprobados en el selector. No se implementa todavía escalada sobre elementos internos, accesorios por capas, animaciones de lectura ni IA generativa.
- Se conservan puerto, almacenamiento y configuración sin botones flotantes, nombre predeterminado Kiremi y nombres personales ya elegidos. Exporta respaldo antes de actualizar.
