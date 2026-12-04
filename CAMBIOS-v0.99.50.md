# Kundari 0.99.50 · Paquete 6 — Experiencia integral, revisión 1

Base: ZIP completo 0.99.45. Este paquete es acumulativo, no una reconstrucción ni un lanzamiento de producción. Los números intermedios 0.99.46–0.99.49 organizan los módulos; no son cuatro releases verificadas independientemente.

## Cambios entregados
- Estudio (0.99.46): resumen por materia de tarjetas revisadas, total y pendientes de repaso, calculado desde los datos actuales. Búsqueda de tarjetas y preguntas por múltiples términos sin distinguir acentos. Actividades recurrentes: notas y prioridad persistentes en los registros existentes; no se altera la planificación de las rutinas.
- Kiremi (0.99.47): información de capacidad mensual tomada del servidor cuando el piloto la devuelve, sin presentar la antigua cuota diaria como una regla universal. Actualización del indicador al cambiar la capacidad y retirada del dato al fallar la comprobación de estado. No se cambia proveedor, historial ni mecanismo de generación.
- Comunidad (0.99.48): navegación por tipos de recurso con filtros que utilizan el catálogo existente, sincronizada con el selector de tipo. La colaboración por invitaciones anterior se conserva; no se agrega edición simultánea ni cobros.
- Mi pequeño mundo (0.99.49): título y acceso directo a los controles de compañía y visibilidad existentes. Se mantienen personajes, tamaños configurables, accesorios y animaciones originales.
- Ajustes y notificaciones (0.99.50): sección de avisos y guía con acceso directo a las preferencias y al reinicio de la guía existente. Filtros de avisos locales por categoría, archivo y restauración de avisos vigentes, sin modificar tareas o eventos asociados. Archivar suprime el aviso mientras siga vigente; no constituye un historial permanente de avisos vencidos. El archivo conserva hasta 1,000 identificadores en el perfil.
- Versión, caché, rutas versionadas, información de release y documentación actualizadas. Los 95 archivos de public/assets son idénticos a la base y todos los archivos anteriores siguen presentes.

## Verificación realizada
- `npm run check`: código de salida 0.
- `npm test`: 875 aprobadas, 0 fallidas, 0 omitidas (870 existentes + 5 nuevas). Se actualizaron los literales de versión de las pruebas de caché sin eliminar sus comprobaciones.
- `KUNDARI_SCREENSHOTS=/tmp/k50screens python tests/experience9950_browser.py`: aprobado. Chromium aislado con almacenamiento y servicios simulados: progreso y búsqueda de tarjetas, archivo y restauración de avisos, conservación de tarea subyacente, guardado de notas y prioridad de rutina, filtro de Comunidad y acceso a nueva sección de Ajustes. Las capturas usan datos de prueba, no datos reales de clientes.
- Sin pruebas físicas en Safari/iPhone/iPad/Mac ni pruebas con proveedores de pago o IA reales, sincronización de producción o Supabase real en esta entrega.

## Límites y siguientes pasos
Esta primera revisión no termina los 29 apartados del Design System ni todos los 104 requisitos acumulados. Quedan por completar: rediseño interno exhaustivo de herramientas, constructor avanzado de rutinas y subtareas, chat con edición/regeneración y streaming real en nube, nuevas conversiones de recursos, colaboración simultánea, revisión visual completa de Comunidad/tienda y mascotas, mejoras de animaciones, unificación integral de perfil/ajustes, renovación completa de spotlight y bienvenida, notificaciones push con aplicación cerrada, permisos y cuotas completas de membresía, almacenamiento y audio, facturación y StoreKit 2. No se activan funcionalidades comerciales nuevas. Los pilotos de paquetes anteriores siguen requiriendo sus propias migraciones y configuración. No se agregan variables de entorno ni migraciones en esta revisión. No se ha desplegado en Render ni modificado la base de datos de usuarios.

## Uso
Conservar respaldos y cambios locales, extraer en un directorio de prueba o rama separada, `npm run check && npm test`, `npm start` (puerto habitual 4173). Revisar los cambios antes de subirlos a GitHub. No sobrescribir datos, secretos ni configuración privada de producción. Consultar CAMBIOS-v0.99.39.md y deploy/PILOTO-9941.md para activaciones previas.
