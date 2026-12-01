# Kundari 0.53.7 — Editor y experiencia de usuario

Actualización acumulativa de 0.53.6. Se conserva el esquema de almacenamiento y el puerto 4173.

- Editor: encabezado compacto, configuración de papel y vista en un menú desplegable, herramientas en una fila desplazable cuando no caben, área de escritura independiente y barra de estado fija de 29 px. Se conservan las herramientas anteriores y los fondos personalizados.
- Favoritas: vista previa visual, búsqueda, selección, orden por arrastre o flechas y restablecimiento.
- Apuntes: opción Eliminar apunte en su menú contextual, confirmación y recuperación mediante papelera.
- Plantillas: Comunidad concentra la exploración de plantillas y los formatos personales. Se conserva la inserción directa de formatos en el editor. Se mejora la presentación de tarjetas y miniaturas.
- Dock: personalización desde Ajustes → Apariencia o pulsación prolongada/clic derecho. Agregar, quitar, reordenar, mostrar etiquetas y restablecer.
- Ajustes: perfil con resumen y edición desplegable; métodos de pago con estados reales; datos y respaldos organizados; Acerca de con versión y autoría Kundari. Indicadores de selección cromáticos. Se actualizan iconos compartidos de navegación.
- Guía: inicia automáticamente después de la bienvenida de un usuario local nuevo; explicaciones por primera visita, recorridos de varios pasos en módulos principales, omisión y reinicio desde Ayuda.
- No se integra publicidad ni se amplía la IA. Los pagos, proveedores de acceso y publicación comercial continúan sujetos a infraestructura real.

## Verificación
Se ejecutan pruebas de Node y el archivo tests/polish537_ui.py con Chromium y almacenamiento simulado. Este último comprueba el tutorial inicial, la configuración del dock, el acceso a plantillas, la barra de estado fija, la resolución móvil, la pulsación prolongada y la papelera. No equivale a una auditoría completa de Safari, dispositivos físicos o todas las herramientas del editor. La renovación de iconos y la creación avanzada de plantillas continúan siendo tareas de mejora.
