# Kundari v0.39.0 · Universo de conocimiento
Base acumulativa v0.38.0. Puerto 4173 sin cambios.
Acceso desde Mi biblioteca > Universo y Apuntes vivos > Conexiones.
Mapa navegable centrado en un elemento, vista lista, búsqueda, filtros por tipo y navegación al original. Incluye colecciones, apuntes, archivos y audios, vínculos existentes, conexiones manuales y sugerencias textuales con términos compartidos. Hasta ocho conexiones por página de mapa. Las sugerencias son locales y heurísticas, no IA semántica; archivos binarios no se analizan. Los enlaces manuales se guardan en el perfil sin modificar el original. Los ejemplos se identifican y no generan sugerencias con contenido personal.
Verificación: 516 pruebas Node, comprobación sintáctica y navegador Chromium aislado con datos de prueba y almacenamiento simulado. Pendientes: Safari, almacenamiento real, lectura de binarios, análisis semántico y pruebas con bibliotecas grandes.
Ejecutar npm i y KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start.
