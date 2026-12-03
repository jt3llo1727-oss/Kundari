# Kundari 0.99.21 — Membresía y organización

Base: ZIP completo aportado por la fundadora, versión 0.99.20. Se mantienen datos, temas, cuenta, almacenamiento, servicios, precios, invitaciones y permisos.

- Mi membresía: se sustituye la navegación de desplegables por una pantalla de resumen y páginas independientes con regreso. Se conservan los contenidos y acciones previos, incluidas comparaciones, calculadora de Soles, códigos, prueba, vencimiento, pedidos y acceso de fundadora a simulaciones. Comparación Free/Premium/Pro por duración, sin convertir las propuestas de Pro en ofertas disponibles. No se cambia el checkout ni el precio; se muestra $0 en Free, acceso autorizado de fundadora y fecha cuando existe. Para acceso activo de pago se remite a pedidos, no se presupone el importe efectivamente pagado.
- Menú Crear de cabecera y biblioteca: carpeta, cuaderno, apunte, seguido de las demás acciones. La opción de carpeta raíz usa el tipo raíz existente. Se mantienen los accesos directos específicos a notas y otras herramientas.
- Organizar biblioteca: controles visuales de vista/tamaño, orden A–Z, Z–A, reciente, cantidad y manual; descripción, recuento y fecha en la raíz; preferencias independientes de apuntes sin carpeta y visualización de archivos. Vista previa con componentes reales de portada; es una muestra reducida, no una copia píxel por píxel de cada distribución. En escritorio se presenta junto a los controles; en móvil debajo. En carpetas, vista y orden de contenido se guardan por carpeta; todavía no se guarda una distribución independiente por tipo de contenido dentro de la misma carpeta.
- Modo Organizar con flechas en carpetas raíz y contenido interno, arrastre con ratón mediante controles existentes. Mientras se organiza dentro de una carpeta, soltar sobre otra tarjeta reordena en lugar de trasladar. La acción Mover se conserva. El arrastre táctil físico no está validado; se ofrecen flechas.
- Portadas: se corrige la silueta de las ocho formas de carpetas (frente, papel y fondo diferenciados) y el marmoleado Composition utiliza la textura sin costuras existente con color personalizable. Etiqueta de Composition más compacta y frontal. Se conservan los otros patrones, fuentes, acabados y ajustes de imagen de 0.99.20. No se afirma equivalencia exacta con todos los bocetos ni se cambian los datos de portada guardados.
- Pendientes anteriores: caligrafía inteligente de trazos libres, publicación de portadas en Comunidad, validación real de sincronización e invitaciones y controles de diseño avanzados. No se modifica configuración de Render, Supabase ni pagos.

## Comprobaciones

- `npm run check`: correcto. `npm test`: 832/832 aprobadas.
- `python tests/refinement9921_isolated.py`: interfaz real mediante módulos JS y CSS de la aplicación en Chromium aislado; almacenamiento, cuenta y red simulados. Membresía gratuita, cambio de precio anual, navegación entre páginas, calculadora y código visibles, ancho móvil 390 px; vista previa de organización, guardado, orden Z–A, reordenamiento por flechas, menú Crear y render aislado de la portada Composition. Capturas a 1440 y 390 px. No es Safari nativo, prueba física de iPad/iPhone, despliegue ni transacción real. Las capturas contienen contenido ficticio.

## Instalación

Desde repositorio limpio en versión 0.99.20: extraer el ZIP, `git apply --check actualizar-09921.patch && git apply actualizar-09921.patch`. Revisar `npm run check`, `npm test`, `git status --short`, confirmar solo los archivos modificados y los dos archivos nuevos de cambios/pruebas. Publicar en el repositorio habitual. No forzar el parche si la comprobación falla.
