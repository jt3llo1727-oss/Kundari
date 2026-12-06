# Kundari 0.99.42 — Diseño e Insertar
Base: 0.99.41-r1. Sin migraciones de datos ni cambios comerciales.
- Seis categorías centradas en una barra más compacta; la interacción Texto, Escritura a mano y Selección de párrafo queda en un único control junto a las pestañas de documentos.
- Diseño lateral con buscador, muestras de papel y fondos, tipografía, títulos, recuadros, stickers, composición, encabezados/pies y plantillas. Las miniaturas corresponden a los modelos existentes; se mantienen los ajustes avanzados.
- Insertar incorpora línea del tiempo editable, símbolos, escritura de fórmulas químicas (Unicode), fecha, salto de página, comentarios, índice navegable derivado de encabezados y notas numeradas al final. No se presentan como notas al pie paginadas.
- Barras de progreso y temporizadores locales configurables. Su estado de práctica se reinicia al volver a abrir; se conserva la configuración inicial. Sin notificaciones en segundo plano.
- Se conserva Inicio y las herramientas previas. Los fondos elegidos mantienen sus ajustes, y los nuevos títulos del estudio creativo utilizan el color de tema por defecto.
- Validación automática de instalación y pruebas del código. Prueba visual en Chromium incluida en tests/editor9943_browser.py; no se pudo ejecutar en el entorno de preparación porque el ejecutable Chromium no estaba instalado (enlace roto). No se afirma verificación visual en iOS, macOS o Render.
