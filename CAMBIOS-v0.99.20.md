# Kundari v0.99.20 — Carpetas, cuadernos e invitaciones

Actualización desde 0.99.19. No modifica los precios, las claves de Render ni los datos de los usuarios.

## Diseño
- Ocho siluetas seleccionables para carpetas: Studio, Frame, Fold, Index, Canvas, Layer, Arc y Slate. Se guardan con las preferencias de portada. Los controles de estilo, colores y tipografía existentes se conservan.
- Nuevos patrones de cuadernos y carpetas: Vichy, rayas, terrazzo, ondas, damero, lunares, art déco, constelaciones, abstracto, corazones, orgánico, Kraft y Cahier. Se renueva el marmoleado Composition y el patrón botánico. Se conservan las opciones anteriores.
- Acabados independientes: original, liso, mate suave, tela fina, papel premium, satinado, cristal suave y soft touch. Se añaden muestras seleccionables. El patrón se pinta en una capa separada del acabado.
- Color del patrón independiente, usando los controles de color existentes y su panel de selección integrado. El diseñador de cuadernos incluye el catálogo de fuentes y fuentes importadas, controles de ajuste, posición, zoom, opacidad, oscurecimiento y visibilidad de etiqueta. Carpetas conserva la carga de imágenes y los ajustes previos, y añade zoom. La imagen privada se guarda en las preferencias del documento, no se publica automáticamente.
- Membresía: texto normal de 16 px, interlineado de 1.65, títulos mayores, más contraste, separación entre apartados y precio destacado. Se conserva el contenido de los desplegables y el catálogo previo; los apartados cerrados permanecen ocultos. No se anuncian compras no habilitadas como activas.

## Invitaciones
- Los usuarios autenticados pueden generar y canjear códigos de referidos incluso con pagos deshabilitados. Se muestra el número de invitados registrados, compras confirmadas y días concedidos. Compartir usa el menú nativo cuando esté disponible y, si no, ofrece copiar el enlace.
- La fundadora autenticada y con clave administrativa puede generar invitaciones gratuitas de 7 o 15 días, vinculadas al correo del destinatario, de un solo uso y con vigencia de canje de 15 días. No es necesario activar pagos para regalar acceso.
- Las invitaciones con precio especial continúan condicionadas a Mercado Pago en modo de revisión y al piloto de acceso; requieren pago verificado. Las recompensas por referidos solo se otorgan al confirmar la primera compra real según las condiciones existentes. No se habilitan cobros ni se cambia la configuración comercial.

## Pendientes y límites
- El área de texto incluye una descripción de uso de Scribble (Escribir a mano) de iPad con la tipografía del editor. No se implementa todavía el reconocimiento de trazos libres, embellecimiento automático ni recuperación de trazos convertidos. No confundir la escritura del sistema con Caligrafía inteligente completa.
- No se habilita la publicación de portadas o diseños en Comunidad; requiere un flujo de permisos, almacenamiento y publicación independiente. La carga personal no publica imágenes.
- No se han completado los controles de rotación de imágenes, tamaño/orientación de patrones ni etiquetas de carpeta avanzadas. Se reutiliza la infraestructura existente.
- Las nuevas formas y los acabados se implementan en CSS sobre los componentes actuales, no son copias exactas de los prototipos. Pendiente revisión visual en Safari/iPad y prueba de sincronización de imágenes entre dispositivos. Las invitaciones necesitan la prueba de extremo a extremo en Render con cuentas reales; las pruebas locales no activan servicios externos.

## Pruebas
- npm run check: correcto.
- npm test: 831/832. Las cuatro pruebas añadidas pasan; el único fallo sigue siendo la comparación de SVG de recursos gráficos anteriores (release542.test.mjs). No se modificaron esos SVG.
- Las pruebas cubren normalización de forma, patrón, acabado, imagen y fuente; conexión con los controles; invitaciones gratuitas sin pagos, permisos y canje único. No sustituyen las pruebas visuales ni de producción.
