# Kundari v0.2.1 · actualización de Kiremi

- `npm test`: 13/13 pruebas aprobadas (9 heredadas y 4 nuevas de formato PNG, referencias de caché y conservación del esquema local).
- `npm run check` y `node --check public/sw.js`: correctos.
- Servidor local: HTTP 200 para inicio, app.js, styles.css, sw.js y los tres PNG nuevos.
- Los tres PNG se inspeccionaron visualmente sobre fondo oscuro; son recortes de la lámina aprobada, no ilustraciones vectoriales nuevas. Los bordes pueden necesitar refinamiento.
- No se realizaron pruebas de interacción en navegador ni migración real de IndexedDB en esta actualización. La compatibilidad de datos se basa en conservar el esquema, nombre de base, origen y puerto. Exportar respaldo antes de actualizar.
- Accesorios fijos, sin capas, animación, voz, IA generativa ni mascota flotante móvil. Se mantiene la funcionalidad previa.
