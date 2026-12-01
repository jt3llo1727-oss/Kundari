# Kundari 0.34.0 — Kairumi Connect

Actualización acumulativa desde el ZIP v0.33.10. No se cambia el puerto 4173, la clave de historial `kundari.kairumi.personal.v1`, ni el esquema de apuntes. Kiremi conserva sus mascotas actuales; los conceptos nuevos no son modelos 3D funcionales.

## Cambios
- Acceso Studio en la cabecera del chat y en las opciones del mensaje. Ventana compacta y adaptable; cerrar con Esc o botón. Conserva el borrador original.
- Selector de tipo de creación, texto revisable, copia explícita al portapapeles y enlace fijo al Core independiente en `http://127.0.0.1:8765/`. No se incluyen notas, adjuntos, memoria ni historial automáticamente. El texto no viaja en la URL; abrir no implica enviar. Si el portapapeles falla, copiar manualmente.
- Comprobación HTTP opcional en `/api/kairumi/connect-status`, protegida por las restricciones de origen local existentes, sin destinos arbitrarios, redirecciones, credenciales ni cuerpo. Solo comprueba una respuesta HTTP correcta; no autentica la identidad de Core.
- El chat único de Kundari sigue usando el motor local existente de Ollama, con las opciones y funciones anteriores. No se ha sustituido por una llamada al Core independiente.

## Actualizar
Respalda apuntes, conversaciones y datos del servidor. Detén la versión anterior. Descomprime y abre esta carpeta. Ejecuta `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start` con Ollama y modelos instalados. Usa el mismo perfil del navegador y http://127.0.0.1:4173/?utm_source=chatgpt.com#k287-about. No borres datos del sitio. Cierra otras pestañas de la versión anterior para permitir actualizar la caché.

## Comprobaciones y límites
- `npm run check`: aprobado.
- `npm test`: 413/413. Cuatro pruebas nuevas. Siete pruebas históricas actualizan únicamente el identificador de caché esperado; se conservan sus comprobaciones de recursos.
- Prueba aislada de Chromium `python tests/kairumi-connect340_browser.py`: aprobada para abrir, seleccionar PDF, conservar borrador e historial, comprobar disponibilidad simulada, copiar texto (portapapeles simulado), URL y cierre con Esc. La navegación real a localhost desde Chromium del entorno fue bloqueada. No se verificó el portapapeles real ni la persistencia real del usuario.
- El código fuente del Core independiente no estaba disponible. Su URL se conserva como destino local conocido; no se verificó que esté ejecutándose. No hay un protocolo de transferencia automática, generación de archivos ni historial/memoria compartidos entre orígenes todavía. No se incluyeron credenciales ni modelos. Ollama, Safari, iPad y comunicación real con Core pendientes de prueba.
- Próximo: contexto autorizado (0.34.1), integración de Studio y devolución de archivos (0.34.2) al disponer de Core. Mascotas nuevas en 0.34.6/0.34.7.
