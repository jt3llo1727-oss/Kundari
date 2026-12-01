# Kundari 0.54.6 · Paquete 03 · Memoria y contexto

Base acumulativa: 0.54.5. Puerto 4173 sin cambios.

- Memoria: selecciona hasta ocho recuerdos aprobados relevantes para la consulta; conserva preferencias generales y excluye recuerdos no aprobados, no relacionados y de otras aplicaciones sin permiso compartido. Búsqueda local por texto o categoría. Los modos de memoria y chat temporal existentes se conservan.
- Contexto académico: opción voluntaria por conversación para incluir actividad, carrera y semestre, nunca nombre, institución o correo. Se muestra la revisión exacta del contexto antes de enviar. No se lee toda la biblioteca. Chats temporales excluyen estos datos.
- Ayuda de Kundari: integrada al chat existente y accesible desde Ayuda. Trece temas de instrucciones oficiales versionadas y búsqueda local, incluso sin modelo. Las consultas nuevas preparadas desde Ayuda se pueden enviar a Kairumi con la guía oficial y revisión de contexto, sin recuerdos, archivos ni apuntes. Las instrucciones locales no son generación de IA.
- Perfil de fundadora: acceso desde Ajustes → Perfil → Cuenta y seguridad cuando la cuenta autenticada coincide con la configuración del servidor. Una segunda clave privada de administración valida el acceso de lectura. Devuelve número de cuentas registradas y cuentas con respaldo en esta instancia. No muestra información de otros usuarios ni inventa métricas. Cobros, estadísticas globales, costos de IA, retiros y pagos de creadores quedan pendientes.
- Pagos: deliberadamente desactivados. No se integra Stripe ni Mercado Pago en esta entrega.

## Habilitar el perfil de fundadora (solo instancia local)

Registra tu cuenta de acceso con correo y contraseña desde Kundari. Configura las variables de entorno del servidor `KUNDARI_FOUNDER_EMAIL` con el correo de esa cuenta local y `KUNDARI_FOUNDER_SECRET` con una clave aleatoria privada de al menos 32 caracteres (por ejemplo, genera una con `openssl rand -hex 32` y guárdala en tu gestor de contraseñas). Introduce estas variables en tu entorno local de manera segura, sin poner la clave en el código ni compartirla en el chat. Reinicia `npm start`. Inicia sesión con tu cuenta y abre Ajustes → Perfil → Cuenta y seguridad → Kundari Admin. El panel solicita la clave por separado. No se habilita con un rol de perfil elegido por el usuario. El correo del perfil personal no concede permisos. No es un sistema de administración para producción: faltan autenticación fuerte, aislamiento de datos por cuenta, despliegue seguro y auditoría centralizada.

## Pruebas

607/607 pruebas automáticas (incluye autorización de servidor con cuentas reales de prueba temporales, búsqueda de ayuda y contexto). Se actualizan tres expectativas de versión de caché, sin eliminar pruebas. Chromium aislado: búsqueda y consulta de ayuda, navegación mediante callback, revisión del contexto y envío con respuesta simulada. El entorno bloqueó navegación directa a localhost en Chromium. No se comprobó Ollama real ni el panel administrativo completo en un navegador con servidor real. El almacenamiento del historial sigue siendo local al perfil de navegador y no se aísla por cuenta piloto; no se sincroniza automáticamente.
