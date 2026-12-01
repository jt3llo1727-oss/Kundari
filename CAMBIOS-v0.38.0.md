# Kundari v0.38.0 · Apuntes vivos
Base acumulativa: v0.37.4. Puerto y almacenamiento sin cambios.
## Funciones
- Botón Apuntes vivos en el encabezado de cada apunte, sin duplicar ni modificar su contenido.
- Comprender: fragmentos del propio documento y acceso a chat contextual de Kairumi.
- Escuchar: abre la herramienta existente de lectura y podcast.
- Memorizar: tarjetas derivadas de ejercicios locales o generadas con Kairumi, con valoración separada de la evaluación objetiva.
- Evaluarme: ejercicios de completar texto sin IA, preguntas de opción múltiple generadas con Kairumi y revisión antes de añadirlas; retroalimentación y resultados persistentes por apunte.
- Conexiones: apuntes de la misma colección, archivos y grabaciones vinculados. No es todavía el mapa inteligente de conocimiento.
- La puntuación es aciertos del último intento sobre todos los ejercicios preparados; no mide dominio total. No se contabiliza material antiguo al cambiar el texto; se pide confirmación antes de reemplazarlo.
## Verificación
511 pruebas Node aprobadas y sintaxis comprobada. Chromium aislado, con almacenamiento simulado: abrir, generar ejercicios locales, responder, ver retroalimentación, repasar tarjeta, cerrar y reabrir, consultar fragmentos y detectar cambios del texto; capturas escritorio y móvil. La prueba larga del chat se interrumpió; no se verificó una generación real con Ollama ni lectura/podcast real en esta entrega. Pendientes Safari, almacenamiento real, modelo local y mapa inteligente; también los pendientes de Kiremi.
## Ejecutar
npm i
KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start
http://127.0.0.1:4173/
