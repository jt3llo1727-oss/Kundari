# Kundari 0.53.2 — Editor y fondos personalizados
Base acumulativa: Kundari 0.53.1. Puerto 4173 sin cambio.
- Accesos visibles Diseño → Fondo / Papel, independientes entre sí.
- Diálogo de fondo reorganizado con vista previa, foto propia (PNG/JPG/WebP), estilos, color y ajustes desplegables de intensidad, brillo, desenfoque, escala y posición; favoritos conservados. La imagen se procesa localmente mediante el mecanismo existente.
- Mejoras visuales de controles y alineación de barra compacta; se conservan los accesos y funciones existentes.
- Inicio en flujo lineal con widgets de anchura uniforme; orden y preferencias existentes conservados. No se modifica la identidad de las colecciones.
- Nueva versión de caché offline. No se altera el formato de almacenamiento.
Verificación: npm run check y 584 pruebas node; tres expectativas de caché actualizadas por cambio de versión. Prueba Chromium aislada con almacenamiento simulado: fondo y papel, preservación de texto a 1440 y 390 px; imagen local y alineación de Inicio. No verificado en Safari físico, almacenamiento real, todos los temas o todas las herramientas del editor. Esta entrega es una primera mejora de interfaz, no la implementación de todo el catálogo de 100 herramientas. No se ha publicado el sitio Work.
