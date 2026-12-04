# Kundari 0.99.34 — Paquete 1, primera revisión acumulativa

Base: archivo completo Kundari-main 4.zip (0.99.31). Esta entrega reúne avances de los tres bloques 0.99.32–0.99.34; no certifica que se hayan completado todos los requisitos de esos bloques.

## Cambios implementados

- Inicio e interfaz: jerarquía tipográfica, controles de búsqueda y personalización, foco visible y ajustes móviles. Se conserva el Dock original, el sol central, los temas y las preferencias existentes; no se sustituyen los fondos ni las mascotas.
- Editor: búsqueda de herramientas por términos y grupos, contador de resultados, navegación por teclado, acceso Ctrl/Cmd+Shift+K, conservación de selección de texto y ejecución de los comandos originales. Refinamiento de la cinta, sin retirar las pestañas existentes ni modificar los datos de apuntes.
- Carpetas y cuadernos: creación rápida con nombre, ubicación previamente elegida, color, patrón y acabado; acceso al estudio avanzado existente. Historial de hasta 40 estados visuales durante la sesión, deshacer/rehacer y restauración confirmada de esos ajustes (no incluye contenido, nombres ni imágenes importadas). Búsqueda de patrones y muestras de marmoleado prioritarias. La carpeta permite alternar entre vista de galería y lista con el renderizador existente. Se mantiene la rueda cromática existente y se mejora el acceso a color, acabado, patrón e imagen. Ajustes adaptativos del estudio para evitar superposiciones.
- Activos originales space-marmoleado.svg y composition-seamless.png idénticos byte a byte a los de la base. Se conservan los renderizadores y formatos de almacenamiento existentes; no hay migración masiva ni modificaciones automáticas de diseños guardados.
- Versión y referencias de caché actualizadas a 0.99.34. No se añaden variables de entorno ni migraciones de base de datos en esta revisión.

## Verificación ejecutada

- `npm run check`: correcto.
- `npm test`: 851 aprobadas, 0 fallidas, 0 omitidas. Se actualizaron expectativas de numeración de versión en pruebas existentes, no se eliminaron pruebas.
- `tests/studio9934_browser.py`: correcto en Chromium aislado con almacenamiento y servicios simulados. Comprueba búsqueda y formato sobre selección real, creación rápida y nombre en la vista previa, búsqueda del patrón original, deshacer/rehacer, vistas de carpeta, renderizado del cuaderno y ausencia de solapamiento entre escenario y controles a 390×844. Para repetir: instalar Playwright para Python y Chromium, ejecutar `CHROMIUM_PATH=/ruta/a/chromium python tests/studio9934_browser.py`. Se generan capturas en test-results o en KUNDARI_SCREENSHOTS. No verifica el servidor de producción, Safari ni dispositivos Apple reales.

## Pendientes y límites

- La modernización general es parcial. Falta la revisión exhaustiva de los temas y fondos en todos los módulos, integración de materiales/transparencias y personalización ampliada de navegación.
- Editor: falta validar todas las herramientas y fidelidad del pegado externo avanzado, flujos de imagen y tabla completos, uso táctil y Apple Pencil. Se conservan las funciones de la base.
- Estudio: falta el inspector completo de tres paneles, copiar/guardar estilos reutilizables, todas las variantes de vista previa, controles adicionales de vetas y composición, edición avanzada no destructiva de imágenes y auditoría de sincronización real. No se reemplazó el marmoleado por una simulación.
- No se modificaron permisos comerciales ni se habilitaron servicios de IA/pagos nuevos; corresponden a los paquetes posteriores. Pendientes también los paquetes 2–4 y la publicación oficial.
- No se probó la sincronización con cuentas reales, Render ni Supabase, ni el funcionamiento en dispositivos Apple físicos. La evidencia visual es de un navegador aislado. No es una versión certificada para publicación comercial.

## Instalación de prueba

Crear respaldo y rama de prueba antes de aplicar. Descomprimir el ZIP completo en la raíz del repositorio (no incluye `.git`, `node_modules` ni el ZIP histórico anidado). Conservar la configuración privada y datos existentes. Ejecutar `npm run check` y `npm test`, comprobar `node -p "require('./package.json').version"` y revisar el comportamiento con datos de prueba antes de integrar a main y desplegar. No cambiar las variables de Render ni aplicar migraciones nuevas para este paquete. No subir el ZIP al repositorio.
