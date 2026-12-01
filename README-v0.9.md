# Kundari v0.9.0 — Comunidad y marketplace local
**Tu mente, tus reglas.**

Versión acumulativa del ZIP v0.8. Conserva la carpeta anterior y exporta un respaldo desde Ajustes. Detén su servidor con Control+C, descomprime Kundari-v0.9.zip, abre la carpeta en VS Code y ejecuta `npm start`. Recarga http://127.0.0.1:4173/ con Cmd+R en el mismo navegador. No borres datos del sitio. Se conserva la base IndexedDB anterior.

## Comunidad y tienda
- Explora cuatro ejemplos originales, busca por título, descripción, autor o materia y filtra por tipo y gratuidad. Ordena por título, precio de referencia o actividad de creación. Guarda favoritos.
- En Perfil de creador guarda un alias y biografía local. No se requiere cuenta. Los recursos propios o importados se distinguen de los ejemplos.
- Crear recurso: selecciona un apunte, una plantilla a partir de un apunte, una colección de hasta 20 apuntes, un mazo de hasta 500 tarjetas o un sticker PNG/JPG/WebP de hasta 1.4 MB. Define título, autor, materia, descripción, color, permiso de uso y precio de referencia. Confirma que tienes derechos y revisa que no haya datos privados. El recurso es una copia local, no una publicación pública.
- Abre la vista previa y Exportar paquete. El archivo `.kundari.json` (máximo 6 MiB) puede compartirse por el medio que tú elijas. Importar paquete permite previsualizar y guardar una copia de un recurso de otra instalación. No importa perfiles, agenda, historiales, grabaciones ni archivos de biblioteca. En documentos conserva texto y formato estructural básico (títulos, listas, tablas, énfasis); elimina imágenes incrustadas, estilos, enlaces y atributos. No conserva la composición gráfica exacta ni lienzos, manuscritos o datos adjuntos; exporta stickers por separado. Los documentos se sanitizan de nuevo al importar y adquirir. La autoría y permisos declarados por terceros no se verifican. No compartas información personal, material protegido sin autorización ni datos clínicos identificables.
- Añadir a mi espacio: crea una nota independiente, una carpeta con copias, una plantilla en Diseño, tarjetas nuevas en Estudio sin progreso previo, o una nota con imagen de sticker. Guarda metadatos de procedencia en los elementos e historial. Las copias no se sincronizan con los originales. Eliminar del catálogo no borra las copias anteriores.
- Los precios positivos solo son simulaciones; puedes probar una adquisición sin que se cobre dinero. El historial muestra $0 cobrado. No hay cuentas de vendedor, transferencia de dinero, saldo, comisión, reparto de ingresos, reseñas, moderación ni publicaciones públicas. No uses estos registros como recibos ni como autorización de acceso de pago.

Los recursos se guardan en el estado local y se incluyen en la copia de seguridad existente. Pendientes: persistencia real en Safari, moderación, identidad autenticada, almacenamiento compartido, catálogo remoto, licencias verificables, pagos, protección de datos y políticas de venta. La IA Kairumi queda para la etapa final (v0.12).

## Documentación histórica de v0.8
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
