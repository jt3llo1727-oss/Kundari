# Kundari Identity · v0.28.13
Base acumulativa: v0.28.12 Subject Studio. Mismo servidor y origen local http://127.0.0.1:4173/.

- Sol minimalista vectorial de doce rayos y nuevos iconos instalables; se conservan las opciones de iconos anteriores. Iconografía de navegación actualizada, no se modifica la cinta del editor ni la apariencia de mascotas.
- Entrada editorial en perfiles nuevos. Registro con correo obligatorio y usuario/teléfono opcionales; acceso con cualquiera de los identificadores registrados. Las cuentas de correo anteriores siguen funcionando. No hay verificación por email/SMS, recuperación automática ni gestión de aliases de cuentas anteriores. El inicio de sesión no separa IndexedDB por cuenta; copias privadas manuales del servidor como antes. No usar como autenticación multiusuario de producción. Modo local conservado.
- Ajustes en columna única; Mis datos al final, seguido de Acerca de esta versión. Crédito provisional: Johana Tello Fragozo (interpretación de «con Z» pendiente de confirmación). Mascotas sin rediseño.
- Crea tus colores: nombres de zonas claros, vista previa en vivo, validación de contraste, mismo modelo de persistencia.

Verificación: `npm run check`, `npm test` (257 pruebas), `python tests/identity2813_isolated.py` (Chromium, módulos reales con almacenamiento y API simulados). Las pruebas HTTP de Node verifican registro, login, alias, conflictos y copia privada. El navegador bloquea navegación al servidor local en este entorno; Safari e IndexedDB real no validados. Las capturas se generan con recursos estáticos incorporados, no con un prototipo HTML independiente. No se borran ni migran datos existentes.
