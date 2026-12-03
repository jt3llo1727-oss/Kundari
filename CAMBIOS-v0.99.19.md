# Kundari v0.99.19 — Estudio de carpetas y cuadernos

Parche acumulativo desde v0.99.17. Incluye todos los cambios de v0.99.18 (ver CAMBIOS-v0.99.18.md). No instalar 0.99.18 por separado.

## Carpetas y cuadernos
- Se usa «Carpetas» en lugar de «Colecciones» en las pantallas de biblioteca, creación, organización y otros textos de interfaz relacionados. Se mantienen los identificadores y la jerarquía existentes; no se migra ni se borra información. Se ocultan Carrera y Tema superior en el diseñador, conservando su ubicación previa o la carpeta desde donde se creó.
- Ambos estudios tienen controles y vista previa diferenciados, con dos columnas en pantallas amplias y una columna en móvil. El selector de color es un panel independiente dentro del editor, sin un modal que tape toda la vista previa; en pantallas estrechas incluye una copia de la vista actual. Se mantienen HEX, RGB, HSL, rueda, saturación, luminosidad, selector nativo, colores guardados, paletas previas y nuevas paletas intensas, oscuras y neutras.
- Carpetas: pestaña superior con forma de carpeta, franja y grosor editables, tamaño de título de 12 a 40 px, estilos diferenciados, vista de ejemplo en biblioteca, materiales independientes (mate, tela, papel, satinado y original) y campo de descripción compacto. Seleccionar manualmente el color del título desactiva el contraste automático; puede volver a activarse.
- Cuadernos: portada propia de cuaderno, tamaño de título de 12 a 40 px, color de título independiente, materiales de portada, vista previa en tiempo real. Se conservan encuadernación, papel, decoración, imágenes, diseños guardados y opciones anteriores.
- El apartado de novedades informa de los dos estudios; los textos de ayuda relacionados con colecciones dentro del módulo principal usan «Carpetas».

## Incluye 0.99.18
Membresía con información organizada y selector de duración, márgenes compartidos en Ajustes, acceso de Administración con título y descripción separados, Su rincón arriba de Mi mascota, retirada de accesos a Mi universo sin borrar datos. El nuevo apartado de neurodivergencia sigue en pausa. No modifica precios, métodos de pago, permisos, Supabase ni variables de Render.

## Verificación
- npm run check: correcto.
- npm test: 827/828; las cuatro pruebas nuevas de 0.99.19 pasan. El único fallo sigue siendo la comparación de los SVG antiguos recuperados para el entorno local (release542.test.mjs). No se incluyen cambios a esos recursos.
- Se verifican rangos de título, persistencia de preferencias mediante la normalización, conversión de color, y conexión de los editores con los controles. No son pruebas visuales de extremo a extremo.
- Chromium bloqueó la navegación local (ERR_BLOCKED_BY_ADMINISTRATOR). La prueba visual y de interacción en Safari/iPhone queda pendiente. El diseño se implementa sobre los componentes existentes, no es una reproducción píxel por píxel del concepto generado.

## Instalación
El ZIP contiene solo actualizar-09919-desde-09917.patch. Aplicar desde 0.99.17. Los dos archivos de cambios y las pruebas nuevas se crean mediante el parche.
