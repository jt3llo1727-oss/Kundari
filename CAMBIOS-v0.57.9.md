# Kundari 0.57.9 · Primera implementación de la renovación integral

Parche candidato sobre la versión 0.57.8. Preparado a partir de su diff, no de un checkout completo. No es la renovación integral terminada ni una publicación validada.

## Incluye
- Perfil: acceso directo a Cuenta, sin tarjeta repetida. Se conservan los demás paneles; Cerrar sesión se mantiene dentro de la cuenta. No cambia la autenticación.
- Mi cuenta: iconos y etiquetas Sincronizar, Seguridad y Copias; descripción breve, acción principal amplia, detalles de sincronización y advertencias conservados.
- Navegación: cuatro accesos inferiores, icono de menú global distinto del de acciones del documento y marca adaptable al tema. Se conservan los accesos existentes desde Más y el menú lateral.
- Estilos adaptables de cabecera, perfil, cuenta y pestañas; ajustes parciales de escritorio. No se modifican las carpetas, contenido de apuntes, esquemas ni lógica de sincronización.
- Identificadores de versión, caché, diagnóstico y pruebas conocidas actualizados. No se borran datos del navegador.

## Antes de publicar
- Ejecutar git apply --check sobre el repositorio real, aplicar solo si pasa, ejecutar npm test y revisar git diff. No usar --reject ni --force.
- Revisar las pantallas reales a 320/375/390/430/768/1024/1440 px, temas claro/oscuro y personalizado, Safari iPhone/iPad y escritorio. Comprobar que Perfil → Cuenta abra el diálogo y que todas las secciones de Ajustes sigan accesibles.
- Probar navegación, editor, grabación, Kairumi y Kiremi, biblioteca, agenda, tienda y notificaciones. La revisión integral de estos módulos necesita sus fuentes completas.
- Probar sincronización bidireccional con cuenta de pruebas y apuntes ficticios, sin sustituir copias personales. Probar conflicto y recuperación. No se comprobó Supabase ni Render.
- Conservar el mismo repositorio y servicio. No publicar hasta completar las pruebas.
