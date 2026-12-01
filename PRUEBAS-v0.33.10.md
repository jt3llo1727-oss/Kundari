# Kundari v0.33.10 · Unified Interface

Base acumulativa exacta: Kundari-v0.33.9.zip. Se mantiene el puerto 4173, el modelo de almacenamiento y los módulos de IA y mascotas.

## Cambios
- Diálogos que usan `openDialog`: cierre superior accesible, etiqueta de título, altura acotada al área visible, controles de foco y desplazamiento, pie separado.
- Propiedades de imagen: cinco acabados rápidos (original, suave, intenso, monocromo y cálido), muestras de la imagen seleccionada y aplicación inmediata en la vista previa. Al guardar se reutilizan los filtros CSS existentes; el archivo original no se cambia. El acabado Original restablece filtros, no la máscara o el encuadre.
- Inserción de tablas: cuadrícula visual para tamaños de 2×2 a 8×8, sincronizada con los campos numéricos (hasta 12 filas), estilos existentes y vista previa.
- Versión, aviso de actualización y caché actualizados. No se cambió el motor Kairumi/Kiremi.

## Verificación
- `npm run check`: correcto.
- `npm test`: 409/409. Tres pruebas nuevas; actualizada la expectativa del identificador de caché.
- `python tests/unified3310_browser.py`: correcto en Chromium, con almacenamiento simulado. Inserción de tabla 4×5, cierre sin insertar, filtro monocromo con vista previa y persistencia del estilo en el editor.

## Límites
La unificación afecta al diálogo común, no a todas las ventanas especiales. Quedan pendientes la unificación de ventanas especializadas, controles avanzados de formas, capas y lienzo libre independiente, pestañas completas de documentos, impresión física, compatibilidad Safari/iPad, PDF.js y almacenamiento real. Los filtros y máscaras CSS no garantizan fidelidad en todos los formatos de exportación. Respalda los apuntes antes de actualizar.
