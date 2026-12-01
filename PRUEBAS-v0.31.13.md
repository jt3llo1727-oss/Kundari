# Kundari v0.31.13 — Intelligence & Companion

Base: v0.31.12. Mantiene el puerto 4173, datos y recursos previos.

Novedades locales:
- Nueva rama desde una respuesta en un chat normal: copia el prefijo, instrucciones y contexto fijado; el original queda intacto. No copia recuerdos vinculados. Las ramas forman parte del mismo historial de Kairumi/Kiremi.
- Memoria y privacidad: importación de respaldos JSON v1 de hasta 5 MB, vista previa y confirmación, sin sobrescribir conversaciones ni activar recuerdos importados. No cambia ajustes locales; límite total 60 chats y 150 recuerdos. No sustituye respaldos de apuntes. No se garantiza deduplicación de respaldos modificados.
- Mascotas: se inmovilizan las poses animadas al estar bloqueadas, en concentración o al editar con la opción correspondiente, y cuando Reducir movimiento está activo. Saludos evitan repetir inmediatamente la misma frase cuando hay alternativas. Se conservan las cinco especies y sus recursos.

Verificación: npm run check, npm test (361/361), python tests/intelligence313_browser.py (Chromium aislado, almacenamiento y respuestas simulados). Seis pruebas de caché actualizan exclusivamente el número de versión conservando las verificaciones de recursos. Las nuevas pruebas cubren ramas, importación, límites y decisión de animación. Capturas externas del navegador aislado: los archivos de imagen del producto no se resuelven en ese entorno.

Pendiente: Ollama real, KAIRUMI Core independiente (no estaba disponible), memoria semántica, generación de imágenes, automatización autónoma y nuevas animaciones/ropa articulada; pruebas físicas de mascotas, Safari, IndexedDB real, nube y pagos. No declarar Alpha estable ni desplegar públicamente el servidor piloto. No se añaden proveedores ni servicios externos.

Inicio: KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start. Instalar y ejecutar Ollama y los modelos por separado. Exportar los apuntes y los chats antes de actualizar.
