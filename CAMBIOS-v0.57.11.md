# Kundari v0.57.11 · Tu mente, tus reglas

Base: ZIP completo de v0.57.10. Se conserva el proyecto, el orden y la selección de widgets, el catálogo de materias, las preferencias, las claves de almacenamiento y el mecanismo de sincronización. No requiere migrar el esquema.

- Cabecera híbrida minimalista/editorial: controles sin recuadros, creación destacada con el color del tema y sin control para reducir la barra lateral. El editor conserva sus controles propios.
- Fondo de Inicio opcional: original (predeterminado), montañas, bruma, papel botánico, cielo estrellado e imagen propia. Acceso desde Inicio > Personalizar > Fondo de Inicio o Mi perfil > Apariencia > Fondo de Inicio.
- Vista previa esquemática inmediata, intensidad, encuadre, opacidad de tarjetas neutras (85–100% para favorecer legibilidad) y restablecimiento. Los fondos prediseñados se generan con la paleta elegida; las imágenes propias se convierten a JPEG optimizado (máximo 1280 px, entrada de hasta 12 MB). No se admiten imágenes SVG arbitrarias ni URL externas.
- En Inicio personalizado la franja superior, borde y sombra desaparecen; las acciones se dibujan directamente sobre el fondo. Una transición tonal suave protege el contraste. La cabecera deja de ser fija en ese modo. Otras pantallas conservan su fondo normal. Las tarjetas de acento, Kairumi, Kiremi y las materias conservan sus estilos.
- Las preferencias se guardan en el perfil mediante el mecanismo existente. No se cambia el servicio de nube. El fondo original se recupera sin cambiar el tema ni los widgets.

## Comprobaciones
`npm test`: 726 pruebas superadas. Pruebas aisladas de Chromium con almacenamiento simulado: 320, 390, 760, 1024 y 1440 px; activación, importación, restablecimiento, cabecera transparente, salida a Estudio y conservación del orden de widgets. Las pruebas no sustituyen la validación de Safari/iOS ni la sincronización real en Render. Los fondos ilustrados son nuevos diseños vectoriales sencillos, no la ilustración exacta del concepto. No se ha publicado esta versión.

## Instalación
Desde v0.57.10: `git apply --check Kundari-v0.57.11.patch.txt` y, solo si pasa, `git apply Kundari-v0.57.11.patch.txt`. Revisar `git status --short`, `npm test` y el diff antes de confirmar. Mantener el mismo repositorio y la URL existente. El ZIP es código completo, no una copia de los datos personales.
