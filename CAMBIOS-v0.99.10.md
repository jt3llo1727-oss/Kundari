# Kundari 0.99.10 — Agenda y acceso con cuenta propia

Base: ZIP de código 0.99.9 exportado por la fundadora. Parche incremental, no reinstalación. No se cambian las claves de IndexedDB/localStorage, estructura Supabase, archivos gráficos ni datos de cuentas. No incluye el parche provisional anterior: no lo apliques además de este.

## Acceso de compañeros

- Render conserva el modo privado por defecto. El nuevo interruptor `KUNDARI_PUBLIC_REGISTRATION=1` en `account-pilot` permite abrir la web, crear cuenta gratuita e iniciar sesión sin la contraseña HTTP Basic. Mantén la contraseña privada existente en las variables: permite volver al modo anterior sin cambiar código. `KUNDARI_ACCOUNT_LIMIT` acepta 1–100; por defecto 10 en modo privado, 100 abierto. No borres Supabase ni cambies sus secretos.
- Sesiones vigentes y cuenta existente se comprueban en rutas privadas. No se permite volver a registrar un correo que conserve una copia anterior huérfana. Se mantienen el rol y clave administrativa de fundadora, origen HTTPS, ámbito de cuenta y permisos. En modo abierto se bloquean las rutas OAuth antiguas no utilizadas.
- Límites en memoria de una sola instancia: 30 intentos de registro y 100 de acceso globales por diez minutos; 8 por identificador, 20 de recuperación y otros presupuestos acotados. No se confía en una cabecera IP aportada por el cliente. Estos límites reducen abuso, pero pueden compartirse y no constituyen protección exhaustiva frente a bots o DoS. No se exige verificación de correo todavía. Abrir primero como piloto de confianza; no anunciar comercialmente hasta validar seguridad, recuperación, privacidad y capacidad real.
- Render permite las rutas de referidos e invitaciones privadas ya implementadas; el servidor financiero continúa verificando cuenta, vigencias, rol y clave administrativa. No se automatiza conciliación de Mercado Pago ni se asignan Soles comerciales.

## Agenda y personalización

- Agenda abre en Día, con «Mi rutina de hoy», progreso y actividades recurrentes existentes. Añadir un pendiente a hoy usa su ID original; se mantiene la fecha de entrega y se comparte el estado de completado. Quitar del día no elimina el pendiente. Se evita presentar la misma actividad dos veces en Día. Las tareas pueden tener hora/fecha de entrega opcionales, marcador propio y color; la materia usa el color de portada ya guardado cuando está disponible. Pendientes permite filtrar por marcador, editar y vincular apuntes. El formulario rápido y las rutinas recurrentes también permiten marcadores y materia; las rutinas recurrentes conservan su control por días de semana.
- Bienvenida Kiremi: «¡Hola! Soy Kiremi, tu nueva compañera de aprendizaje.» Nombre preferido voluntario, editable y con consentimiento existente para enviar el apodo al proveedor. Se mantienen preferencias previas, no se repite la bienvenida si ya se completó.
- Promoción de tres días en Mi membresía y acceso desde el diálogo Premium. La disponibilidad se consulta al servidor; no se activa al registrarse, ni se cobra automáticamente. Se conserva el plan gratuito inicial. No incluye un gestor de campañas promocionales nuevas.
- En Acerca de, el sol de Kairumi usa la máscara original sin mosaico de color (negro claro/blanco oscuro). Ajustes acotados de espaciado en navegación superior y barra continua inferior; Dock flotante intacto.
- El service worker verifica que la página precargada corresponda a la versión, separa recursos esenciales de archivos gráficos opcionales, comprueba novedades automáticamente y espera guardado y contexto seguro antes de pedir activación. No borra almacenamiento de usuarios. Con varias pestañas activas o trabajadores anteriores, se puede aplazar hasta cerrar las pestañas; los recursos opcionales no obtenidos podrían no estar disponibles sin conexión. No se garantiza recuperación de datos no guardados ni continuidad de todas las PWA Safari antiguas sin prueba física.

## Instalación y publicación

Desde 0.99.9 (sin parche provisional):

```
unzip -o Kundari-actualizacion-09910.zip
git apply --check actualizar-09910.patch && git apply actualizar-09910.patch
node -p "require('./package.json').version"
npm test
npm run check
git add -u && git add public/agenda9910.js tests/agenda9910.test.mjs CAMBIOS-v0.99.10.md
git commit -m "Kundari v0.99.10"
git push origin main
```

No usar `git add .`. Si el chequeo de parche falla, no forzar. Haz respaldo de apuntes y Supabase antes de desplegar. Render: desplegar último commit primero en privado y comprobar `/healthz` = 0.99.10. Después, Environment: agregar `KUNDARI_PUBLIC_REGISTRATION=1` y conservar todas las variables actuales; guardar y desplegar. Comprobar `curl -I https://kundari.onrender.com/` (esperado 200) y registro de una cuenta nueva desde navegador privado; comprobar que la cuenta sea gratuita y no pueda abrir administración ni datos de otra cuenta. Comprobar invitaciones, guardado y sincronización. Si hay incidencias, retirar `KUNDARI_PUBLIC_REGISTRATION` o poner `0` y desplegar; se restaura la protección Basic. No borrar ni restablecer almacenamiento de navegador.

## Comprobación local y límites

El ZIP reducido contiene código, no todos los recursos. Se usaron recursos de la copia anterior exclusivamente para ejecutar pruebas, sin incluirlos en el parche. Las pruebas de nuevo registro, permisos y Agenda pasan; la comparación de iconos de aplicación con los SVG antiguos falla igualmente en la base 0.99.9 con esos recursos. Ejecuta la suite completa en Codespaces, con los recursos reales, antes de publicar. No se han probado Safari físico, Render, Supabase ni cobros reales. Este parche no realiza el despliegue ni certifica un lanzamiento público comercial.
