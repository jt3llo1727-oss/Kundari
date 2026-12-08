# Kundari 0.99.48 R5 — Corrección de Mi apariencia

- Navegación por categorías, controles solo después de seleccionar una categoría y regreso a la galería.
- Sin vista previa gigante. Miniaturas diferenciadas por estilo, con colores del tema activo.
- Claro, oscuro y automático visibles en Temas; controles compactos y deslizadores con valores y color del tema.
- Restaurar, Cancelar y Aplicar arriba, con posición sticky. Sin galería de acabados de membresía.
- Dock móvil: radio, opacidad, borde y estilo en navegación real. Se mantienen las preferencias y funciones anteriores.
- Arranque: conservar estilo original y reiniciar servidor al cambiar el identificador de compilación.

## Comprobaciones
- npm run check: correcto.
- Prueba visual R5: PASS, a 1440, 1024, 834, 390 y 320 px de ancho (Chromium, no dispositivos físicos). Comprueba estilo, valores del dock, guardar, cancelar y ausencia de desplazamiento horizontal. Capturas en artifacts/appearance9952/R5-*.png.
- Suite completa inicial: 933 aprobadas, 7 fallidas, 1 omitida. Fallos de pruebas anteriores con identificadores R3 o simulador de vista previa retirado. No se declara suite completa aprobada.
- Sin publicación en Render. Se conserva rama prueba-09948 y respaldo R4. No se modifican datos personales.

## Activar en Codespace
El código R5 ya está aplicado. Reiniciar npm start si corre una compilación previa. Verificar curl -fsS http://127.0.0.1:4173/release.json y abrir puerto 4173.
