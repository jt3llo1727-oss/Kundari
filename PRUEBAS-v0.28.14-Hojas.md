# Notebook Studio — Hojas (revisión de v0.28.14)

Base: Notebook Studio · Pantalla completa. Puerto y versión sin cambios.
- Personalizar cuaderno > Hojas: selección visual y vista previa de blanca, crema, rayada, cuadriculada o punteada.
- El tipo se guarda como preferencia del cuaderno, se incluye en las nuevas plantillas de diseño y se hereda al crear páginas o subpáginas. Las plantillas antiguas mantienen compatibilidad.
- Nueva página y Nuevo cuaderno permiten elegir el papel. Las páginas existentes conservan su apariencia salvo selección expresa de aplicar a todas.
- El editor usa su sistema de apariencia existente; no se altera HTML de los apuntes.

Verificación: npm run check correcto; npm test: 260/260. Chromium con almacenamiento simulado: selección visual, guardado del valor predeterminado, creación de nueva página con herencia y aplicación explícita a las existentes; comprobación de atributo del editor. Pendientes: Safari, IndexedDB real y exportación de los tipos de papel en todos los formatos. La vista previa ilustra el papel, no reproduce el contenido del apunte.
