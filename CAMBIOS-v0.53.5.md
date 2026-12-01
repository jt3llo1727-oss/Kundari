# Kundari 0.53.5 — Distribución y contraste

Actualización acumulativa de 0.53.4, sin migración de datos ni modificación de los módulos de IA, el puerto 4173 o el diseño de las colecciones.

- Recuadro superior y barra lateral mantienen el color elegido. Los botones del recuadro, la selección de la barra lateral y los selectores neutros usan blanco en modo claro y carbón en modo oscuro, con texto e iconos legibles. Las acciones destacadas, marcas de color y controles de marca pueden conservar su tratamiento especial.
- Barra de herramientas superior del editor: pestañas repartidas en todo el ancho, grupos compactos con reparto del espacio disponible y salto de fila entre grupos en pantallas intermedias; desplazamiento horizontal en pantallas pequeñas. Distribución de inserción y herramientas contextuales ajustada; se conservan iconos, títulos accesibles, funciones, selección y fondos personales.
- Actualización de la versión y caché del service worker. Si sigue apareciendo la versión anterior, guardar y cerrar todas las pestañas de Kundari antes de volver a abrir la aplicación.

## Verificación
- `npm run check`: correcto.
- `npm test`: 589/589; se actualizaron tres comprobaciones que referenciaban el nombre de la caché anterior.
- `python tests/appearance535_ui.py`: 64 combinaciones (16 colores × 2 modos × 2 tamaños) del recuadro superior, y distribución de Inicio a 1440, 1024, 768 y 390 px, además de navegación de las cinco pestañas.
- `python tests/editor535_ui.py`: formato de selección, marcador compartido, contexto local de Kairumi, pestañas, herramientas completas, fondos y menú en móvil.
- Pruebas UI en Chromium aislado con almacenamiento y proveedor simulados; no certifican Safari, dispositivos físicos, sincronización, autenticación externa real ni contraste exhaustivo de cada elemento de todos los módulos.

## Pendientes
Panel de propiedades avanzado, miniaturas avanzadas, zoom y paginación profesional, auditoría funcional integral y pruebas reales de persistencia y dispositivos. Apple y Google requieren configuración del servidor y credenciales. No se ha publicado la versión en el sitio de Work. No se introducen funciones nuevas de IA.
