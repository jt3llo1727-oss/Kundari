# Kundari v0.57.1 — Lector de alta definición

- Renderización separada del tamaño CSS. La densidad automática toma en cuenta devicePixelRatio (hasta 2); alta definición solicita 2–3 y máxima 3–4, sujeto al límite de seguridad.
- Zoom de 50 a 300 % con nueva renderización, ajuste al ancho o a la hoja, controles de lectura ampliada y salida con Escape. Se conserva la posición normalizada de las anotaciones.
- Límite de dimensiones de 4096 píxeles y 8 millones de píxeles por página; la interfaz muestra la resolución obtenida y si se alcanza el límite. No mejora la resolución del archivo original ni aplica IA de ampliación.
- El visor básico del navegador continúa disponible si falta PDF.js. Los controles avanzados se habilitan cuando se abre el PDF con el motor avanzado.

## Instalación
En una carpeta nueva el motor instalado en la carpeta anterior no se transfiere automáticamente. Copiar la carpeta completa `public/vendor/pdfjs` desde 0.57.0 a la misma ruta de 0.57.1 (crear `public/vendor` si falta), o ejecutar `npm run lector:instalar` en 0.57.1. Conservar la dirección local y las copias de seguridad. Después `npm run start:ia:cel`.

## Verificación
701 pruebas automáticas superadas y comprobación de sintaxis. En Chromium con motor PDF simulado se comprobó una densidad de 2 píxeles por píxel CSS, redibujado al cambiar zoom, selector de calidad, ajuste de hoja y salida de lectura ampliada con Esc. Falta validar PDF.js real y Safari Retina; no se incluyó el motor opcional en este ZIP. No se activaron cobros ni publicación.
