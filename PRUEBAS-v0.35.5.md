# Kiremi Gait Lab · v0.35.5
Base: v0.35.4, mismo puerto y almacenamiento. Respalda tus datos antes de sustituir la carpeta.

Ajustes → Mi mascota → Laboratorio de caminata. Reproduce a 1× o 0.5×, pausa, retrocede o avanza un fotograma. 16 cuadros del GIF transparente anterior del hurón y 12 cuadros por cada una de las otras especies recuperados de los atlas Life existentes. Tamaño uniforme por especie y alineación vertical de apoyo; no se mezclan siluetas. El laboratorio no sustituye los recursos del modo compañía. Conserva accesorios y diseños previos; las alternativas pueden diferir de los retratos actuales. No se activa movimiento automático con estos atlas.

Pruebas: npm test 454/454; npm run check correcto. Chromium aislado: cuatro atlas cargados, transparencia en las esquinas, avance manual, pausa exacta y movimiento reducido. Dos pruebas históricas actualizadas únicamente para comprobar el nuevo identificador de caché.

Límites: los fotogramas Life contienen recortes imperfectos (incluyendo zonas residuales del escenario y colas cortadas). El hurón puede parecer que corre en algunos cuadros. No son cuatro nuevas animaciones ni una caminata anatómicamente validada. Todavía faltan modelos articulados, revisión visual por animadores, accesorios independientes y pruebas completas en Safari/iPad. No presentar como perfeccionamiento definitivo.
