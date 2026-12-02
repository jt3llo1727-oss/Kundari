# Kundari v0.90.0 — Región y pilotos protegidos

Actualización acumulativa desde v0.80.0. No borra apuntes, no cambia el diseño base ni activa pagos comerciales.

- **Primer inicio:** formulario regional antes del acceso, sugerencias del dispositivo sin GPS. Ajustes > Idioma y región permite cambiar preferencias de idioma, país/territorio, moneda y zona horaria. 10 traducciones del formulario, 249 territorios; la interfaz restante sigue en español. Preferencias guardadas por navegador, sin sincronización. Moneda preferida y formato de fecha de vista previa, no conversión ni cobro en moneda extranjera.
- **SPEI:** piloto de solicitudes de membresía con importe MXN tomado del catálogo del servidor, referencia única, estado pendiente, revisión y rechazo. No usa una CLABE real, no solicita transferencias, no acredita membresías ni Soles. Ingresos reales registrados: cero. No hay integración bancaria, conciliación, renovaciones ni contabilidad automática. Stripe sigue únicamente como entorno anterior de prueba.
- **Kundari Admin:** acceso local existente por cuenta de fundadora y clave privada; consulta y revisión de solicitudes de prueba. No habilitado en Render. El registro de gastos manual de versiones anteriores se conserva.
- **Comunidad:** piloto conectado en servidor local, perfil voluntario con alias y biografía, búsqueda, seguir/dejar de seguir, conteos y ocultar perfil con eliminación de conexiones. Identificadores públicos aleatorios; no comparte correo, apuntes, foto privada ni datos bancarios. No hay fotos públicas, recursos publicados en red, avisos ni enlaces compartibles. El catálogo anterior permanece local e independiente.
- **Seguridad:** sesión autenticada y ámbito de cuenta para todas las rutas nuevas; autorización adicional de fundadora para revisión; límites del piloto y precios determinados por servidor. Cabeceras de protección contra incrustación y cambios de URL base; no equivale a auditoría de seguridad. Las rutas nuevas no se habilitan en el piloto Render ni requieren migración Supabase.

Validación: 752 pruebas Node correctas, revisión de sintaxis. No se probaron servicios bancarios ni despliegues externos. El navegador con servidor HTTP fue bloqueado por el entorno; no representa una prueba end-to-end de dispositivos reales. No está listo para lanzamiento comercial ni tiendas.

## Actualización
Desde v0.80.0, guardar el archivo de parche en el repositorio y ejecutar:

```sh
git apply --check Kundari-v0.90.0.patch.txt && git apply Kundari-v0.90.0.patch.txt && git status --short
```

No se requiere migración SQL para esta versión. Probar primero localmente con `npm test`, `npm run check` y `npm start`.
