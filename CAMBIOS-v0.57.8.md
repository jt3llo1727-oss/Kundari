# Kundari v0.57.8 · Sincronización y experiencia móvil

Actualización acumulativa sobre la v0.57.7 (commit desplegado d602a17). Mismo repositorio, servidor Render, URL y base Supabase. No requiere nuevas variables ni migración SQL.

## Sincronización
- Al abrir una cuenta con una copia remota verificable, un espacio local vacío o con únicamente la guía oficial intacta y sin otros registros recupera automáticamente los datos y preferencias del servidor. Antes de reemplazar una guía existente se conserva el respaldo local completo dentro de la base de esa cuenta, en la misma transacción. Se puede exportar desde Copias y almacenamiento → Respaldo local de recuperación, pero no es necesario para sincronizar.
- Si la guía fue editada, existen datos personales o hay cambios en ambos dispositivos sin una base común, el reemplazo automático se bloquea. No hay combinación automática de ediciones simultáneas. La copia antigua no verificable sigue requiriendo revisión explícita.
- Con una base común, los cambios locales se envían automáticamente con control de revisión. Al abrir la app o regresar a Inicio, se comprueban y recuperan los cambios remotos sin conflicto; mientras se escribe o se usa una ventana no se fuerza una recarga. Revisión periódica aproximada: 20 s mientras la aplicación esté visible. En otros espacios se avisa de cambios remotos pendientes. No es sincronización de edición simultánea en tiempo real.
- Se conserva la referencia de la revisión remota verificada y la huella local posterior al saneamiento. Límite del piloto: 1 MiB por solicitud. El historial personal de Kairumi sigue local. No cambia la autenticación ni el aislamiento por cuenta.

## Interfaz
- Barra inferior del teléfono con cuatro iconos equidistantes (Inicio, Biblioteca, Estudio y Agenda), sin etiquetas visuales ni flecha separada. Se mantienen nombres accesibles. Los tres puntos de Más se trasladan a la barra superior.
- Acceso directo para cerrar sesión desde el menú lateral, perfil y Más. Se mantiene aviso de guardado pendiente.
- Indicador de guardado compacto y discreto, con estado visible y acceso a sincronización. Se distribuyen los botones de Cuenta y sincronización y se centran las acciones principales. Se oculta el botón lateral redundante cuando el menú de escritorio está expandido; se conserva la apertura cuando esté contraído.
- Comprobación de actualización al regresar a la app; se mantiene activación segura del nuevo service worker (no se borran datos del navegador). Los ajustes visuales globales requieren revisión adicional en otras ventanas y Safari.

## Pruebas
- npm test: 723 pruebas aprobadas, 0 fallos, incluidas las nuevas decisiones de recuperación y conflicto.
- Chromium aislado: arranque de los módulos reales con red, almacenamiento y SHA-256 simulados por el arnés (hash real calculado fuera del navegador); una guía local se sustituye por cinco apuntes y tema personalizado azul, conservando el respaldo local. Cuatro botones inferiores iguales, sin etiquetas, y Más arriba. No se usaron datos reales.
- Regresión de editor en Chromium aislado: Enter y escritura directa; 13 controles sin superposición en 1440/1024/768/390 px.
- La navegación HTTP/HTTPS del entorno está bloqueada (ERR_BLOCKED_BY_ADMINISTRATOR); queda pendiente ejecutar tests/cloud578_browser.py con IndexedDB real y API simulada, y probar Safari y Supabase reales. No afirmar todavía sincronización real validada.

## Publicación
Aplicar el parche sobre la v0.57.7 y desplegar el último commit en el servicio existente. Comprobar /healthz: 0.57.8. Cerrar las pestañas antiguas de Kundari o aplicar la actualización que aparece, sin borrar datos. Abrir la misma cuenta en iPhone; comprobar que se recuperen los cinco apuntes y el tema. Si no sucede, conservar ambas copias y revisar el diagnóstico antes de cualquier sustitución. No enviar una copia vacía desde el teléfono.
