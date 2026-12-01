# 0.56.4 · paquete 21: infraestructura de despliegue
- Servidor separado para piloto protegido por proxy HTTPS, dominio exacto y secreto de proxy.
- Modo preview sin API por defecto; modo account-pilot explícito y limitado a sincronización/cuenta.
- Docker Compose, Caddy, volúmenes persistentes, healthcheck, contenedor Node no root y sin publicación de puerto interno.
- Guía de configuración DNS, credenciales, respaldo y validación en deploy/README.md.
- Conserva servidor local y editor. Sin dominio contratado, despliegue real, IA pública ni cobros. No apto aún para datos reales de múltiples usuarios.
