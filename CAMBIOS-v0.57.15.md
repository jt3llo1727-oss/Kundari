# Kundari v0.57.15 — Kairumi y Kiremi

Base: v0.57.14. Se conserva una única sesión de conversación entre panel lateral y vista completa. No se cambian el esquema de almacenamiento, la autorización de fuentes, los planes, los cobros ni los servicios externos.

- Cabecera y compositor refinados, controles táctiles, foco visible y acceso directo al diagnóstico mediante el indicador de conexión.
- Historial con cierre explícito, selección accesible, búsqueda enfocada al abrir y cierre al elegir un chat en un panel estrecho.
- Evita reconstruir la conversación cuando la identidad visible no cambia; mantiene la posición de lectura y el cursor al redibujar el mismo chat cuando corresponde.
- Si falla la consulta de estado, desactiva las capacidades anteriormente configuradas en vez de mantenerlas como disponibles.
- Kiremi conserva la pose de descanso durante más tiempo, según su energía, sin modificar los recursos gráficos.
- Actualiza versión, caché y novedades.

Validación local: npm test (731/731), npm run check, tests/assistant5715_isolated.py en Chromium a 320, 390, 760, 1024 y 1440 px con almacenamiento y servicios simulados. Se comprobó el mismo nodo de chat y el borrador al cambiar de pantalla, búsqueda y selección de historial y acceso al diagnóstico. No se verificaron generación real, Render, Supabase, Safari físico, cobros, sincronización remota ni auditoría de seguridad. El límite de sincronización no se modifica.
