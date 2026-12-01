# Kundari 0.57.0 — Segunda auditoría técnica
Base acumulativa 0.56.9. Sin rediseñar el editor, cambiar datos de cuenta, activar cobros ni publicar el servicio.

## Cambios
- Diagnóstico integrado: comprueba por HEAD la disponibilidad HTTP de ambos módulos de PDF.js, exige tipo JavaScript y longitud positiva. No confunde un HTML de error con un motor instalado. Un estado disponible significa que los archivos son accesibles, no que un documento se haya renderizado.
- El visor nativo identifica la página de referencia manual: no promete sincronizar la navegación interna de Safari. La biblioteca no muestra instrucciones técnicas permanentes.
- Se protegen las cargas asíncronas de PDF contra resultados de un documento anterior y se liberan las tareas del motor si falla el renderizado. Se limita el lienzo a 4096 px por lado y unos 8 millones de píxeles para reducir el riesgo de bloqueo por páginas enormes. MIME WASM preparado para componentes compatibles.
- Diagnóstico CLI e interfaz coherentes con la versión actual. Se actualizó el caché de la aplicación, conservando los nombres y espacios de almacenamiento.

## Verificación
698 pruebas Node superadas, sintaxis correcta, diagnóstico HTTP real en servidor local sin Ollama. Pruebas aisladas en Chromium: diagnóstico y retorno al chat, título de impresión único, menú del lector móvil, referencia manual y bloqueo de sesión mediante evento simulado. El archivo PDF del escenario de interfaz es un fixture mínimo, no una prueba de renderizado real. El motor PDF.js no se pudo descargar porque el registro npm no resuelve en este entorno. Se mantiene el instalador opcional histórico; requiere revisión de versión y seguridad antes de producción. No se verificaron Ollama, Stripe, Brave Search ni Whisper reales, IndexedDB en Safari ni el alojamiento remoto.

## Siguiente fase
Cerrar todas las pestañas y respaldar antes de actualizar. Ejecutar `npm i` y `npm run start:ia:cel` desde la nueva carpeta. Con el servidor abierto, `npm run diagnostico` en otra Terminal permite comprobar la disponibilidad. Revisar el informe en Ajustes/diagnóstico de Kairumi. No habilitar beta pública ni cobros reales. Preparar acceso de fundadora local como siguiente configuración; no enviar la clave privada por chat. Validar proveedores, seguridad de producción y sincronización antes de lanzar.
