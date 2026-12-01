# Kundari 0.36.1 — Refinamiento de interfaz

Base acumulativa 0.36.0. No se modifican los identificadores de carpetas, apuntes, archivos ni grabaciones. No requiere reiniciar datos.

- Widget Studio: 18 widgets existentes refinados y uno nuevo de grabaciones (19 en total). Controles de tamaño con nombres completos, estilos de color visuales, mejoras de contraste, listas, métricas, calendario y estados vacíos. Se conservan preferencias existentes. No todos los widgets tienen una composición totalmente distinta por tamaño: el catálogo conserva sus variantes anteriores donde no se sustituyeron.
- Biblioteca: dos pestañas (Mis apuntes y Mis archivos). Materias y carpetas se muestran en Mis apuntes; los apuntes sueltos y el acceso a todos los apuntes permanecen. Mejoras de navegación y filtros dentro de materias, formatos y tarjetas de archivos.
- Creador de materias: General, Iconos, Tipografía y Avanzado reorganizados, estilos guardados y explicación de altura en vista previa. Altura corta 126 px, automática de referencia 160 px, mediana 186 px, larga 240 px (mínimos; el contenido puede crecer). Diseño y plantilla de carpeta existentes conservados. Se actualizan icono, fuente y controles de rango en la vista previa.
- Dock: flotante centrado solo con posición inferior + modo iconos en escritorio. Las demás posiciones y la navegación móvil conservan su comportamiento. No incluye Dock nativo del sistema operativo.
- Audios: grabadora, lista, estados vacíos y estilos de reproductor y transcripción refinados. Conserva la lógica de grabación y reproducción existente. El minirreproductor persistente aún no está implementado.

## Ejecución
`npm i` y `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`.
Abrir http://127.0.0.1:4173/.

## Validación y límites
`npm test`: 470 pruebas. Dos pruebas históricas se actualizaron para comprobar la nueva clave de caché del service worker. `npm run check`: validación sintáctica. `tests/home361_isolated.py`: navegador Chromium con módulos reales y almacenamiento simulado; prueba catálogo y variantes de tamaño (desbordamiento horizontal), altura y guardado de materia, iconos/fuente/radio, biblioteca, Dock, pantalla de audio y ancho móvil. No prueba micrófono real, archivos reales, transcripción, datos persistentes de producción ni Safari. Capturas de datos simulados. No es una copia pixel-perfect de la referencia artística. Cerbero, widgets nativos del sistema y minirreproductor persistente quedan pendientes.
