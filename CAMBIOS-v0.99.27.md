# Kundari 0.99.27 — Pegado visual e historial de edición

Base: 0.99.26. Conserva el servicio, los datos y las cuentas existentes. No requiere restablecer el almacenamiento.

- Historial acotado por documento para escritura, formato, título y cambios de contenido. Cmd+Z / Cmd+Shift+Z y Ctrl+Z / Ctrl+Y; flechas de edición separadas de navegación. Hasta 50 instantáneas, limitadas por memoria. No es un historial permanente de versiones entre sesiones.
- Pegado con formato original por defecto (si el usuario no eligió previamente otra modalidad). Mantiene estilos compatibles de tarjetas, cuadrículas, columnas, gradientes, bordes, tablas y encabezados; CSS interno de HTML convertido a estilos locales. Los controles de formato existentes siguen disponibles.
- Reconocimiento de enlaces de imágenes de ChatGPT sin extensión. Intenta descargar e incrustar los recursos compatibles; cuando CORS lo impide, conserva referencia remota segura y ofrece sustitución manual si falla. No usa proxy de servidor ni solicita credenciales. Las imágenes remotas no incrustadas requieren conexión.
- SVG compatibles se convierten en PNG para preservar su aspecto sin ejecutar código externo. No son diagramas vectoriales editables. Fórmulas LaTeX y bloques nativos compatibles siguen siendo editables; controles externos sin datos/código se conservan como texto o se adaptan cuando es posible (casillas y detalles). No ejecuta scripts pegados ni puede reconstruir automáticamente toda la interacción propietaria de ChatGPT.
- Los datos que no existen en el portapapeles (estilos calculados, imágenes no accesibles, código de widgets) no se pueden reproducir de forma idéntica. Para mayor fidelidad, usar HTML con recursos incrustados.

## Verificación local
- npm run check: correcto.
- npm test: 841/841 pruebas aprobadas.
- Chromium aislado: atajos de teclado, botones de edición, títulos, pegado y reapertura, tablas, cuadrículas, CSS de filas alternas, SVG, fórmulas y bloques nativos. Al importar el HTML real de Triage, conserva las cinco tarjetas y las filas alternas. Del texto real Estado de choque identifica 14 imágenes, ocho tablas y tres fórmulas; esto verifica reconocimiento, no disponibilidad de las imágenes remotas.
- Pendiente: copia real desde ChatGPT en Safari/iPhone y sincronización real de un apunte importado. El entorno de pruebas usa almacenamiento simulado. No se ha verificado fidelidad píxel a píxel de todas las capturas ni una corrección específica de la última captura que no se pudo inspeccionar.
