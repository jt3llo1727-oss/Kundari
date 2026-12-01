# Kundari v0.36.3 · Notebook Studio
Base: ZIP v0.36.2 entregado por la usuaria. Puerto local 4173 sin cambios. No se modifica el esquema IndexedDB ni la ubicación de los datos de cuenta.

## Correcciones
- Creador de colecciones, carpetas y temas: vista previa original grande a la izquierda, panel de herramientas a la derecha; en móvil apilados. General reorganizado y Diseño preservado.
- Tipografía: catálogo existente, búsqueda, categorías, favoritos, elección de familia persistente y ajustes de tamaño, grosor, alineación y color. Las fuentes del sistema dependen de disponibilidad local.
- Ejemplos: instalación voluntaria en Mis apuntes y Mis archivos para cuentas existentes; ocho archivos reales y contenido de demostración. Se conserva la carga inicial en cuentas nuevas. Prevención de duplicados y limpieza de archivos parciales si falla la carga.
- Apariencia: 16 paletas con dos círculos, cuadrícula de ancho completo, acciones de color separadas.
- Navegación: elección directa entre barra continua y Dock flotante, independiente de Solo iconos. La posición se coloca abajo al seleccionar cualquiera de estos estilos.
- Kiremi: cálculo de posición libre alrededor del botón del chat y barras de navegación; evita superposiciones. No se añadieron saltos específicos ni se rediseñó Cerbero.

## Comprobaciones
479 pruebas Node aprobadas y comprobaciones de sintaxis. Servidor local respondió en 4173. Chromium aislado con almacenamiento simulado: bienvenida, ocho archivos, retirada y carga manual, selección y guardado de Georgia, cambio a Dock y retorno a barra continua, sin errores de JavaScript en esos recorridos. El entorno bloqueó la navegación directa a localhost desde Chromium; falta comprobar Safari, IndexedDB real y animaciones de mascota en dispositivos del usuario. No se revisaron todos los visores ni widgets nativos.

## Actualización
Cierra la versión anterior (Ctrl+C en Terminal), descomprime este proyecto, abre Terminal en su carpeta y ejecuta `npm i` y `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`. Abre http://127.0.0.1:4173/ en el mismo navegador y perfil. Si se conserva una vista antigua, cierra todas las pestañas de Kundari y vuelve a abrir el enlace para que el service worker pueda actualizarse. No borres datos del sitio. Recomendamos exportar respaldo antes de actualizar.
