# Kundari v0.8.0 — Organización académica
Tu mente, tus reglas.

Versión acumulativa sobre el ZIP de v0.7. Exporta tu respaldo desde Ajustes y conserva la carpeta anterior. Detén su servidor con Control+C, descomprime Kundari-v0.8.zip y abre Kundari-v0.8 en VS Code. Ejecuta `npm start`. Recarga http://127.0.0.1:4173/ en el mismo navegador con Cmd+R. No borres los datos del sitio: mantiene IndexedDB y el formato de respaldo anteriores.

## Agenda académica
En Agenda encontrarás seis pestañas:
- Resumen: actividades de hoy, próximas entregas, pendientes y vencidos.
- Calendario mensual: selección de día, navegación entre meses y actividades; muestra también las clases recurrentes.
- Horario: clases semanales por día, horas, materia, aula y semestre opcional. Advierte de posibles cruces entre clases del mismo periodo; no es un detector de todos los conflictos entre periodos distintos. Las clases sin semestre se repiten indefinidamente.
- Actividades: tareas, exámenes, sesiones de estudio y eventos; fecha, hora opcional, prioridad, materia y semestre. Puedes editar, completar y eliminar registros. Los pendientes de la versión anterior se mantienen.
- Calificaciones: registro manual de evaluaciones en escala de 0 a 10 con pesos porcentuales, incluyendo evaluaciones aún no calificadas. Muestra promedio ponderado de lo calificado, aporte a la nota final, peso restante y promedio necesario para alcanzar una meta. Los cálculos se separan por materia y semestre. Se indica si el total de pesos supera el 100% o si la meta excede lo alcanzable. La proyección supone que todo el peso restante puede obtener una nota de 0 a 10; no sustituye reglas institucionales de redondeo, exención o recuperación. Para evaluar con otra escala, convierte previamente a 0–10. No hay promedio global ni importación de calificaciones institucionales.
- Semestres: nombre y fechas de inicio/fin. Las materias son las carpetas existentes de apuntes. Crear materia desde Agenda crea una carpeta compartida con el editor. Al eliminar un semestre se conservan sus registros, pero quedan sin semestre (las clases se repetirán sin límite de fechas hasta que se reasignen).

Todos los registros son locales y forman parte del respaldo general; no hay sincronización con calendarios, notificaciones del sistema ni IA. Los ejemplos mostrados en la captura no se precargan en el perfil del usuario. Los filtros y la meta de calificación se mantienen durante la visita a Agenda, no entre sesiones. Los módulos de editor, biblioteca, audio, estudio, mascotas, diseño y planes de demostración se conservan.

## Siguiente etapa
v0.9 Comunidad y marketplace; v0.10 infraestructura y cobros reales; v0.11 perfeccionamiento integral; v0.12 Kairumi; v1.0 lanzamiento. La documentación anterior se conserva en README-v0.7.md y demás archivos históricos.
