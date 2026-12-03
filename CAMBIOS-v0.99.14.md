# Kundari 0.99.14 — acceso claro, guía inicial y exportación

**Base:** 0.99.12. Parche acumulativo que incluye las modificaciones de 0.99.13. No instalar la 0.99.13 antes de este parche.

## Cambios nuevos
- Registro: nombre de usuario opcional, validación durante la escritura, explicación de espacios y caracteres permitidos, sugerencias de formato y comprobación de disponibilidad existente. No garantiza la disponibilidad de una sugerencia. El servidor sigue siendo la autoridad. En inicio de sesión se explica la diferencia entre nombre completo y usuario; los teléfonos con espacios siguen admitidos. Sin cambiar requisitos de contraseñas ni borrar campos ante errores.
- Ajustes → Accesibilidad cognitiva → Repetir guía de bienvenida: usa el recorrido spotlight original (tour537), no un nuevo registro ni un manual. Conserva las preferencias, el tema y los documentos. Si el Inicio está simplificado, muestra temporalmente el Inicio original para localizar sus controles; recupera el modo elegido al cerrar el módulo inicial.
- Editor: corrige las variables de color de la cabecera en modo claro/oscuro y adapta el espaciado superior móvil. No cambia el orden de los controles. La captura aportada mostraba texto prácticamente invisible sobre fondo claro; falta comprobar la geometría en el dispositivo real.
- Exportación: ancla de descarga insertada en el DOM, enlace manual en el diálogo de exportación del editor, guardado del texto reciente y vida útil de 10 minutos para los enlaces. Impresión PDF mantiene las páginas hasta afterprint (con limpieza de seguridad posterior); cierra el diálogo de vista previa antes de imprimir. No requiere plan de pago ni envía documentos a un servidor.
- Formatos existentes: Word DOCX (diseños complejos se simplifican), HTML, Markdown y TXT; PDF mediante el sistema de impresión. No se añade un generador PDF directo, PNG multipágina ni un formato nativo nuevo en esta actualización.

## Incluye la 0.99.13
Inicio adaptable opcional, ajustes de accesibilidad agrupados, región México predeterminada, acceso directo tras confirmar sesión, nombre personalizado del compañero, iconos en guías y coordinación de actualizaciones. Consulta CAMBIOS-v0.99.13.md.

## Verificación
Ejecutar npm run check y npm test. Pruebas específicas de validación, teléfono, enlace manual, ciclo de impresión, acceso a guía y registro offline. Falta validación funcional con Safari/iPhone/iPad/Android y despliegue real. No se cambian imágenes originales, precios, Supabase ni variables de Render.
