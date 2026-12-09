# Kundari 0.99.62 — Inicio, navegación y widgets

Base: copia local de 0.99.61. Esta actualización es incremental y no modifica los datos del usuario ni los esquemas de base de datos.

## Diseño aprobado
- Retira la cabecera de navegación global en los módulos. Notificaciones y Más herramientas permanecen accesibles; las rutas y las acciones propias del documento siguen en el editor. No se eliminan las acciones de creación dentro de su módulo.
- Inicio editorial, marca pequeña, fecha sin línea horizontal, franja derivada del tema que desaparece al activar un fondo personalizado. Fondo existente detrás de la interfaz.
- Buscador, Mis favoritos editable (se guarda el orden), acceso no flotante a Personalizar Inicio.
- Mi día: semana seleccionable, contadores y agenda del día con datos reales.
- Mi rutina: anillo de avance, casillas interactivas, completadas y pendientes; usa el estado real de las rutinas.
- Inicio predeterminado sin bienvenida duplicada, chat, Mi actividad ni Concentración. Se conserva el catálogo completo y la configuración de widgets que el usuario haya realizado anteriormente.
- Galería de widgets modernizada, tamaños y orden existentes, vistas previas reales y reasignación del espacio de filas sin reordenar los widgets.
- iPhone/iPad: mismo Dock de cinco posiciones, cuatro accesos personalizables y solecito central; no hay lanzador flotante duplicado. Mac conserva navegación lateral y personalización existente.
- No se modifica la apariencia interna de Mi biblioteca, Estudio, Agenda, Audio ni de otros apartados, salvo la retirada de la barra global.

## Validación
- Comprobación de sintaxis y suite Node de la aplicación.
- Pruebas agregadas para selección de favoritos, semana local, rutinas reales, persistencia de configuraciones anteriores y distribución de widgets.
- Prueba de navegador reproducible en tests/home9962_browser.py: escritorio, tablet, teléfono, tema claro/oscuro y variantes, fondo, navegación y editor.
- Prueba visual de Chromium ejecutada en una copia temporal del Codespace: 1440, 1024, 834, 390 y 320 px con borgoña, salvia, lavanda y oscuro; comprobación de navegación, agenda, rutinas, favoritos, galería y herramientas del editor. Fondo personalizado: franja desactivada. Pruebas en navegador emulado, no en hardware físico. No publicada.

## Instalación
Este paquete contiene únicamente los archivos que cambian con respecto a la copia local de la 0.99.61 y la documentación. Haz respaldo antes de sustituir archivos; si hay cambios propios en tu copia, revisa las diferencias antes de continuar. No ejecutes git reset, git clean ni borres archivos para instalar. Conserva tus datos y las configuraciones existentes.
