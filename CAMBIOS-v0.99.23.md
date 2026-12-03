# Kundari v0.99.23

Base: v0.99.22. No requiere cambios en la configuración de Render, Supabase ni en los pagos.

- Selector compartido de color: 42 muestras cuadradas, acceso secundario a rueda, saturación, luminosidad y códigos; sin selector de grupos. Se conserva la paleta personal y su edición. Seleccionar un tono de la rueda inicia en saturación 100% y luminosidad 50%; los ajustes manuales permiten oscurecer o desaturar después. Las muestras y códigos HEX válidos se aplican exactamente.
- Los colores principales se agrupan bajo la vista previa; el selector se abre en la columna de controles, sin ocultar la vista previa de escritorio. Se elimina la muestra redundante de la biblioteca. El color del símbolo se edita junto a los iconos. Los iconos vectoriales del catálogo y las pestañas usan negro en modo claro y blanco en oscuro; se preservan los emojis y los símbolos de portada personalizados.
- Acabados en un único grupo de muestras; imágenes propias como apartado independiente. La intensidad del patrón controla la opacidad real; las formas Index y Layer y las proporciones de vista previa se refinan. Los estilos de carpeta guardados incluyen forma y color del patrón.
- Cuadernos: misma portada Composition, controles de color compactos, sin paletas de portada/lomo/etiqueta duplicadas. Se conserva la personalización de las hojas y diseños guardados. Símbolo explícito de etiqueta Composition visible cuando se selecciona.

Validación: 832 pruebas Node aprobadas y prueba aislada de Chromium para color exacto, rueda, intensidad de patrón, formas, iconos claro/oscuro, acabado de cuaderno y vista de hojas. Las pruebas de versión se actualizaron a 0.99.23. No se ha verificado Safari en dispositivos físicos, la carga de imágenes reales ni la sincronización de estos cambios con cuentas remotas. No se ha publicado en Render. Los diseños de referencia siguen siendo conceptuales, no se afirma equivalencia pixel a pixel.
