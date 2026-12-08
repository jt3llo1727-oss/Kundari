# Kundari 0.99.50 — Ajustes (candidata)
Base: 0.99.49, rama prueba-09950. No modifica main ni publica en Render.

- Mi perfil: presentación horizontal compacta, acciones junto al nombre, actividad y cartera; distribución 85 % creador / 15 % Kundari, Soles y días de recompensa separados. Los datos no disponibles se indican sin inventar saldos.
- Mi membresía: tarjeta central, periodos y comparación de planes, seis paquetes de Soles, selección de regalo Premium o Pro y destinatario. En móvil las tarjetas se desplazan dentro de su propio contenedor.
- Invita y gana: enlace, progreso, reglas, recompensas por tipo y apartados de historial; se conservan los límites del servicio actual.
- Mi apariencia: agrupación de opciones, controles y vista previa aislada, permisos Free y estilos de navegación existentes. Se conserva la barra lateral aprobada.
- Ajuste móvil: separación del menú de Ajustes y el panel activo, botón de regreso accesible.

## Comprobaciones
npm run check; npm test: 941 pruebas, 940 correctas, 0 fallidas, 1 omitida (antes del último ajuste CSS). Pruebas de navegador settings9954_browser.py: cuatro apartados a 1440, 834, 390, 320 px; regalo, scroll de planes y seis paquetes correctos. Simulación Chromium, no pruebas en dispositivos físicos.

## Límites
Candidata para revisión visual de la fundadora; no se certifica coincidencia pixel a pixel con todas las referencias. No se activan cobros, regalos reales ni recompensas económicas nuevas. Los datos que no devuelve el servicio se muestran como pendientes. No se adelantan Kairumi, mascotas, Origen o Celestial.

## Instalación y recuperación
El ZIP es una copia del código fuente completo, no datos privados. Descomprimir en carpeta nueva, ejecutar npm ci, npm run check, npm test y npm start. Abrir el puerto 4173 en Codespaces (o el indicado por el servidor). No borrar almacenamiento de usuario. En el repositorio actual conservar la rama prueba-09950 y revisar el resultado antes de integrar. Para recuperar la base anterior, crear una rama aparte desde d46c5e5; no utilizar reset destructivo sobre los cambios.
