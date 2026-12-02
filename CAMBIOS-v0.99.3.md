# Kundari 0.99.3 — coherencia visual y refinamiento

Base: Kundari 0.99.2. Parche incremental.

- Jerarquía de títulos y ancho disponible unificados en los módulos principales, sin alterar documentos ni datos.
- Mi pequeño mundo: cinco opciones equilibradas en escritorio y dos columnas con última opción a todo ancho en móvil; constelación vinculada al tema; se retira el acceso duplicado al vestidor de Mi mascota.
- Cuenta: pestañas Cuenta, Seguridad y Copias con contraste explícito, sin reservar espacio para paneles ocultos; acciones compactas y copias agrupadas. Se corrige el cierre del diálogo.
- Mi perfil: campos y respaldos reorganizados; idioma y región siguen dentro del perfil.
- Dock flotante: se retiran las reglas de la 0.99.2 que superponían el estilo anterior; iconos sin recuadros permanentes, hover y selección diferenciados. No se garantiza una reproducción exacta del Dock antiguo sin validación visual de la usuaria.
- Kiremi: ancho ampliado, historial lateral en escritorio expandido, acceso visible a Opciones, controles agrupados, nueve vistas previas de estilos funcionales. Se mantienen los costos fuera del compositor y el acceso a Kairumi sin añadir servicios externos.
- Caché y metadatos actualizados a 0.99.3. No hay cambios de esquema de base de datos, lógica de pagos o almacenamiento de apuntes.

Validación: 767 pruebas automatizadas de la suite; prueba aislada Chromium 390/1440 px de Mi pequeño mundo, perfil, Cuenta y nueve estilos de chat con servicios simulados. No se ha realizado despliegue ni probado Safari, el Dock en una Mac real o todos los temas y módulos. La conexión real de Kairumi y la validación de compra, acceso y renovación siguen pendientes; cobros reales desactivados. La aplicación independiente Kairumi no se ha desarrollado en esta entrega. No se audita seguridad comercial ni se certifica sincronización real.

Instalación: git apply --check actualizar-0993.patch && git apply actualizar-0993.patch
