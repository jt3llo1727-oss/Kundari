# Kundari 0.99.37 R3 — Refinamiento editorial

Esta revisión mantiene los cambios acumulativos de 0.99.37 R2. No introduce migraciones ni cambios en identidad, cuentas, IA, membresías, sincronización, almacenamiento, datos, portadas, fondos o personalizaciones.

- Barra superior de categorías con icono y texto; cinta integrada y controles agrupados. Los colores activos coinciden con la barra del tema elegido.
- Panel lateral de categorías con jerarquía de títulos, cuadrícula compacta y etiquetas breves; mantiene la distribución inferior en móvil.
- El buscador oculta grupos vacíos, cuenta coincidencias, abre grupos relevantes y restaura sus estados al borrar la búsqueda. Escape limpia la búsqueda o cierra el panel; el foco vuelve a la pestaña.
- Ajustes de tamaño de fuente, botones y espacio libre inferior. No se sustituyen los comandos ni sus motores.
- Compilación y caché independientes: 0.99.37-r3; el número de versión sigue siendo 0.99.37.

## Comprobaciones
- npm run check: correcto.
- npm test: 869 pruebas, 868 correctas, 0 fallos y 1 omitida.
- Prueba de navegador ampliada en tests/editor9937_browser.py. No fue posible ejecutarla porque el ejecutable local de Chromium no está disponible y el navegador remoto no pudo acceder al servidor local. La verificación visual de R3 en dispositivos queda pendiente.
- No se afirma que los pagos o nuevas restricciones de membresía estén implementados en este paquete.
