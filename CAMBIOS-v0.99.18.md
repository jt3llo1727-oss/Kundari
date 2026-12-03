# Kundari 0.99.18 — Membresía, ajustes y mascota

Base necesaria: 0.99.17. No cambia Supabase, precios, permisos ni datos de usuario.

- Mi membresía: plan actual al principio; ocho apartados desplegables (beneficios, planes, IA/Soles, pagos, renovación, prueba/códigos/recompensas, condiciones, motivo del cobro). Se conservan las tablas de precios y comparación, calculadora, pedidos, vigencias, códigos, prueba voluntaria, propuestas y simulaciones privadas. Selector de duración con precio Premium y referencia Pro; Pro, Plus y Max siguen sin estar a la venta. El pago Premium utiliza la misma verificación de servidor. No cambia el cobro ni los límites de IA.
- Ajustes: contenedor de ancho completo y padding común para perfil, sincronización, apariencia, accesibilidad, membresía y referidos. Se elimina el límite de 760 px de accesibilidad dentro de Ajustes. Acerca de mantiene su diseño (solo cambia el número de versión).
- Kundari Administración: componente con tres columnas, icono, bloque vertical título/descripción y flecha. Se conserva la comprobación de cuenta autenticada y permiso de fundadora.
- Mi mascota: conserva el acceso existente y muestra Su rincón arriba de las opciones de identidad. Movimiento, widgets, estudio y personalización del hábitat siguen disponibles. Se retiran los accesos de Mi universo y el antiguo panel de Mi mundo; los datos y modelos existentes no se borran. El nuevo espacio neurodivergente y el nuevo acceso al Dock quedan en pausa.
- Nueva colección: etiqueta de descripción independiente; campo de dos filas y 70 px, con pregunta dentro de la zona de escritura y relleno superior de 17 px.
- Accesibilidad cognitiva: se mantienen el infinito, las preferencias y herramientas de la versión anterior. No se añade una nueva sección.

## Pruebas

- `npm run check`: correcto.
- `npm test`: 823/824; las 4 pruebas nuevas pasan. Persiste la discrepancia previa de SVG antiguos recuperados para el entorno local (`release542.test.mjs`). No se modifican los recursos gráficos.
- Verificación visual en Safari/iPhone y con cuenta real pendiente; no se realizan compras reales durante las pruebas.

## Instalar

El ZIP incluye únicamente el parche (el archivo de cambios ya forma parte del parche, para evitar conflictos al descomprimir).
