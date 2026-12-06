# Kundari 0.99.38 — Editor contextual
- La cinta superior cambia con Inicio, Insertar, Diseño, Dibujar, Estudiar y Vista; las acciones principales se mueven desde sus controles existentes, y Más abre/cierra el panel lateral de acciones adicionales.
- Selección activa con el color de la barra del tema; etiquetas breves, iconos y grupos compactos. Conserva las ubicaciones alternativas de herramientas.
- Formularios de pendientes y rutinas agrupados por actividad, fecha/repetición y organización; la prioridad usa botones conectados al selector original.
- Personalización de carpetas y cuadernos: controles compactos y sección activa reflejada en la vista previa, manteniendo materiales y acabados existentes.
- Explora Kundari conserva logotipo, búsqueda y tarjetas; 2 columnas en móvil y distribución adaptable en pantallas mayores.
- Distintivos Premium y Pro en las comparativas existentes; Pro sigue marcado como propuesta. No cambia precios, permisos, cuotas ni facturación.
- Actualización acumulativa desde 0.99.36 y las compilaciones reconocidas de 0.99.37. Sin migraciones de datos ni archivos privados.

## Verificación
- `npm run check` y suite Node: consultar resultados reales de la entrega.
- Se actualizaron pruebas del navegador para la cinta contextual y tamaños 390/834/1440. No pudo ejecutarse esa suite aquí porque falta el ejecutable de Chromium. Pendiente validación visual en navegador real, especialmente iPhone/iPad y escritorio.
- No se verificó despliegue, sincronización real ni compras en Render.
