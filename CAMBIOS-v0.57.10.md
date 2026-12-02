# Kundari v0.57.10 · Refinamiento visual multiplataforma

Base comprobada: Kundari-main(1).zip, commit de origen 4f37eeb1980bbb98cc19157b825afad90a4ed490, v0.57.9. El parche de v0.57.9 incluido en la base puede revertirse; no modifica la función de Inicio ni el modelo de widgets, por lo que se preservan el orden y preferencias existentes (la estructura de v0.57.8). No se restablecen preferencias de usuarios.

## Cambios
- Se retira el control de contraer la barra lateral de la cabecera de escritorio. Ajustes > Barra lateral contiene las opciones existentes y el nuevo control de ocultación; si se oculta, se ofrece un acceso a navegación y perfil en Más herramientas.
- En la navegación móvil estándar se añade el sol de Kairumi en el centro, con el mismo chat y sin lanzador flotante duplicado. Se respeta la navegación alternativa elegida por el usuario. Chat móvil de ancho completo.
- Mi perfil: navegación de lista con información personal, cuenta/sincronización, privacidad/seguridad, almacenamiento, membresía, ajustes, datos y ayuda. Los accesos reutilizan las pantallas existentes. Administración solo tras autorización del servidor. Se conserva la confirmación de cierre de sesión.
- Estudio: siete pestañas compactas y desplazables, indicador activo dependiente del tema, conservación del desplazamiento al cambiar de pestaña.
- Cabecera, tarjetas de Inicio, botones de acceso rápido y proporciones móviles refinados con las variables de los temas. Kiremi flotante más pequeño en móvil. No se sustituyen carpetas de materias, portadas, hojas, herramientas del editor o datos.
- Se actualizan versión, diagnóstico y caché del service worker sin cambiar las claves de almacenamiento ni la lógica de sincronización.

## Verificación realizada
- `npm test`: 723 pruebas superadas, 0 fallos.
- `node --check` para los módulos de interfaz modificados.
- Prueba aislada de Chromium (`python tests/renewal5710_isolated.py`): 320, 390, 760, 1024 y 1440 px; apertura/cierre de Kairumi móvil, ausencia del control lateral, navegación de Estudio y presencia de Mi perfil. No es una prueba nativa de Safari ni una auditoría exhaustiva de todos los módulos.
- La prueba de recuperación en navegador con origen HTTP fue bloqueada por el entorno (ERR_BLOCKED_BY_ADMINISTRATOR). No se ha verificado la sincronización real entre dispositivos, la publicación en Render ni Supabase. La lógica de conflictos y recuperación se conserva. Verificar con cuenta y apuntes de prueba antes de desplegar.

## Instalación en repositorio existente
Desde v0.57.9, con el parche en la raíz: `git apply --check Kundari-v0.57.10.patch.txt`, luego `git apply Kundari-v0.57.10.patch.txt` solo si la primera instrucción no falla. Ejecutar `npm test`, revisar `git status --short` y `git diff`. No forzar el parche. Mantener el mismo servicio y URL. El ZIP completo es una copia de código, no un respaldo de datos personales.

## Pendientes
Revisión visual detallada de cada pantalla (incluyendo editor, biblioteca, Agenda, notificaciones, tienda y ventanas), temas oscuros/personalizados en dispositivos reales y sincronización bidireccional real. Los acabados independientes mate/cristal/editorial/esencial siguen siendo una propuesta, no una función nueva en esta entrega.
