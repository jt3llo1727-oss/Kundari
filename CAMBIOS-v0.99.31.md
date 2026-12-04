# 0.99.31 · Sincronización segura

Base: 0.99.30 (conserva sus funciones anteriores).
- Combinación de bibliotecas por registros y recuperación de ancestro común cuando existe.
- Versiones paralelas de apuntes si ambos se editaron; revisión remota CAS, copia de rescate IndexedDB y comprobación de conflicto entre pestañas.
- Sincronizar ahora funciona como operación de sincronización, no solamente como comparación.
- Contraste del resultado en ajustes y mensajes de estado actualizados.
- Soporte de copias de hasta 64 MiB en el piloto con migración aditiva de Supabase y `KUNDARI_LARGE_SYNC=1` en Render.
- Nuevo identificador de versión/caché 0.99.31-r1.

Activación: `deploy/SINCRONIZACION-9931.md`.
