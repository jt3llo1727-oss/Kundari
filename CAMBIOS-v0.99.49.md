# Kundari 0.99.49 — candidata de revisión

Base recuperable: 1162cae (0.99.48 R5). Rama local prueba-09949. Sin publicación.

Ajustes reorganizados; perfil, membresías, invitaciones, apariencia, mascota, privacidad, almacenamiento, ayuda y acerca de. Vista previa con render real aislado. Free puede guardar modo claro/oscuro; las personalizaciones avanzadas requieren Premium o superior.

Verificado en Chromium: once secciones, selección de Soles, vista previa aislada, aplicación de modo y bloqueo Free; anchos 320, 390, 834 y 1440. No equivale a dispositivos físicos.

Pendiente: tres pruebas del estudio de apariencia, validación de Premium/Pro/Origen, perfiles públicos y QR, integración de soporte y almacenamiento remoto real. Las mascotas nuevas, animaciones y Kairumi funcional avanzado quedan para después. No activar compras nuevas.

Para probar: npm install; npm run check; npm test; npm start. Abrir puerto 4173. Las pruebas visuales usan un servidor aislado en 4188 y datos de prueba. No borrar datos ni cache del usuario.

Recuperación: conservar rama y commit original; usar git switch prueba-09948 para consultar la base, sin descartar cambios sin guardar. No desplegar en Render hasta aceptación.
