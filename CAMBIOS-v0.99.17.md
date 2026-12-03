# Kundari v0.99.17 — Biblioteca, perfil y accesibilidad

Actualización directa desde 0.99.16. Conserva las cuentas, los apuntes, las colecciones, los precios, los temas y la navegación original. No requiere cambios de Supabase o Render.

## Biblioteca y colecciones
- Apuntes sin carpeta debajo de Mis colecciones, con galería de documentos por defecto y vistas Portadas, Mosaico o Lista opcionales; tamaños y orden de notas separados de la vista de colecciones. Se conservan los controles de mover, personalizar, ordenar y ocultar el apartado.
- Personalizar Mi biblioteca incorpora una vista previa de los recursos existentes, controles de vista y tamaño separados para colecciones y apuntes, y secciones visibles. La vista previa es una miniatura, no una edición del documento.
- Editorial: composición asimétrica, icono arriba, nombre grande. Clásico: composición centrada. Se mantienen las imágenes, colores, fuentes e iconos elegidos. La nueva composición determina la alineación y la jerarquía del título en estas vistas.
- Campo de descripción con más altura y separación.
- Mi universo conserva un único mapa de conocimiento, abierto en una ventana amplia desde Biblioteca o desde el mundo personal; se retira el segundo botón redundante del mundo, no su diseño.

## Ajustes y perfil
- Encabezados de Apariencia, Cuenta y sincronización, Membresía y Accesibilidad cognitiva utilizan la estructura de Invita y gana. Acerca de e Invita y gana conservan su diseño (solo se actualiza la etiqueta de versión de Acerca de).
- Mi perfil: foto arriba centrada, nombre, alias de cuenta si está disponible, distintivo de fundadora cuando corresponde y métricas sociales de datos locales. Seguidores remotos no habilitados; se muestran como no disponibles, nunca como una cifra inventada. Se conservan edición de perfil, actividad y cartera.
- Avatar de la parte inferior de la barra lateral: se elimina la segunda capa de recorte y la decoración del contenedor, sin modificar archivos de imagen. Se requiere comprobación visual en Safari real.

## Accesibilidad cognitiva
- Infinito en Ajustes, encabezado y guía interactiva. El recorrido inicial continúa en Ayuda, no se añade otra copia.
- Perfiles combinables de concentración, sensibilidad sensorial, lectura y organización. Activar un perfil agrega preferencias compatibles y no borra las existentes. Opciones gratuitas, voluntarias, sin diagnóstico y sin consumo de IA.
- Memoria externa reutiliza Vaciar mi mente; conserva la conversión a pendientes y las ideas existentes.
- Modo de saturación con accesos a captura, tarea pequeña, energía, concentración y pausa.
- Anticipar el día muestra las actividades previstas. Pausas y transiciones de 1, 3 o 5 minutos, con reloj visual y sin sonido, mientras el panel está abierto. No se cambian fechas ni se ejecutan avisos externos.
- Se recuerda la energía seleccionada, último apunte y fragmento de lectura; elección de prioridad por fecha, prioridad alta o menos pasos registrados. No se inventa la duración de las tareas.
- Estudiar con mi compañero reutiliza la sesión de concentración existente de 25 minutos; no es un sistema nuevo de videollamada, presencia remota ni conversación automática.
- La regulación sensorial de esta versión se limita a las preferencias ya existentes de baja estimulación/movimiento y la zona de pausa silenciosa. Las mejoras de lectura sincronizada, control individual de sonidos, glosario, apoyo numérico, comunicación IA avanzada y otras adaptaciones propuestas se reservan para iteraciones posteriores.

## Instalación
Desde el repositorio en Codespaces, partiendo de 0.99.16:

```sh
unzip -o Kundari-actualizacion-09917.zip
git apply --check actualizar-09917.patch && git apply actualizar-09917.patch
node -p "require('./package.json').version"
npm run check && npm test
```

No ejecutar los pasos de publicación si el parche no se aplica o hay fallos nuevos. Revisar el estado de Git antes de preparar archivos.

```sh
git add -u && git add CAMBIOS-v0.99.17.md tests/refinement9917.test.mjs
git commit -m "Kundari v0.99.17"
mkdir -p ~/kundari-respaldo/09917
mv Kundari-actualizacion-09917.zip actualizar-09917.patch ~/kundari-respaldo/09917/
git pull --rebase origin main && git push origin main
curl -s https://kundari.onrender.com/healthz
```

Render debe devolver release 0.99.17. Si Safari sigue mostrando una versión antigua, abrir https://kundari.onrender.com/actualizar una vez confirmado el despliegue.
