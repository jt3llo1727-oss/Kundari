# Kundari v0.91.0 — Navegación multilingüe, divisas y Comunidad conectada

Actualización incremental desde 0.90.0. Se mantiene la estructura, personalización y espacio de datos existentes. No incluye información bancaria personal ni activa cobros.

- Idioma: 10 opciones en preferencias regionales; traducción de los textos conocidos de la navegación principal, parte de la pantalla de acceso y fecha de Inicio. No se reescriben apuntes. El editor, guía interactiva, avisos, módulos, mensajes de error y demás pantallas aún requieren traducción y revisión lingüística, incluida la disposición completa de derecha a izquierda para árabe. Las preferencias siguen siendo del navegador.
- Divisas: consulta del XML diario oficial del Banco Central Europeo mediante el servidor, con caché de una hora y fecha de la cotización; se rechazan datos inválidos o de más de siete días. Convierte desde MXN a monedas disponibles en ese conjunto de referencias, con importe original visible y aviso de que no es cotización comercial. Vista previa en Idioma y región y equivalencias de los planes en el diálogo SPEI de prueba. Si la divisa o el servicio no están disponibles, conserva MXN. No todos los países tienen tasa y no hay cobros internacionales.
- Comunidad: perfiles voluntarios, seguidores, búsqueda, publicación y retiro de novedades textuales, feed de cuentas seguidas. Los recursos se introducen como títulos y descripciones públicos, no archivos ni apuntes. Ocultar perfil elimina conexiones y publicaciones. No se incluyen fotos públicas, enlaces de perfil, entrega de plantillas, mensajería, moderación comercial ni notificaciones push/correo.
- Render: Comunidad habilitable solo con KUNDARI_COMMUNITY_PILOT=1 y modo account-pilot, con autenticación existente y ámbito de cuenta. Persiste en Supabase usando el registro acotado pilot900.json, una sola instancia de servidor. El modo preview, la configuración por defecto y las rutas de administración/pagos permanecen bloqueados. La beta sigue limitada a diez cuentas. Sin migración automática de datos comunitarios locales.
- SPEI: permanece como simulación sin depósitos, créditos, membresías reales ni datos bancarios. La conexión bancaria y conciliación verificable, el saldo real de Soles, la activación de membresías pagadas, el libro financiero real, las políticas de tiendas y la auditoría externa de seguridad siguen pendientes. No se ha conectado Banco Plata ni se ha verificado una CLABE.

## Validación
756/756 pruebas Node y npm run check. Prueba HTTP local de dos cuentas y persistencia tras reinicio con Supabase simulado, incluyendo rechazo de acceso administrativo y retiro de contenido ajeno. Prueba de navegador Chromium aislado en 390 y 1440 px de bienvenida, traducción y navegación con tasa simulada. No se ha desplegado Render ni consultado el servicio bancario, Supabase real o el XML del BCE en ejecución. Las traducciones aún no cuentan con revisión profesional. No se declara listo para venta o lanzamiento.

## Actualización desde 0.90.0

```sh
git apply --check Kundari-v0.91.0.patch.txt && git apply Kundari-v0.91.0.patch.txt && git status --short
npm test
npm run check
```

Para habilitar Comunidad en el piloto privado de Render, tras revisar el SQL y confirmar las migraciones anteriores, ejecuta `deploy/supabase910.sql` en Supabase SQL Editor. Amplía únicamente la restricción de nombres de registro de la tabla existente, sin borrar datos ni cambiar RLS. Configura `KUNDARI_COMMUNITY_PILOT=1` en el servicio Render que ya tenga `KUNDARI_CLOUD_MODE=account-pilot`, y despliega. Mantén una sola instancia y el acceso privado. Si se omite la migración o la variable, no habilites Comunidad cloud. No se requiere para uso local.
