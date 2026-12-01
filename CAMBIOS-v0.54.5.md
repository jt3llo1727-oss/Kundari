# Kundari 0.54.5 · Paquete 02

Base acumulativa: 0.54.4. Mantiene el puerto 4173.

- Biblioteca: menú contextual al pasar el cursor, o pulsar para fijarlo/abrirlo en táctil. Se abre hacia el interior en los cuatro bordes. Incluye materias, carpetas, árbol de notas y notas sin carpeta si existen. Elimina el árbol duplicado en el menú y los apuntes recientes del desplegable. Acceso a biblioteca completa desde el encabezado del panel.
- Icono original: sol de círculo y doce rayos rectos recuperado de 0.54.1. Conserva el color de tema y las opciones de personalización de 0.54.3. Los iconos ya instalados dependen del sistema operativo.
- Kairumi: perfiles rápido (768 tokens máximos de salida), equilibrado (2048) y detallado (4096). El servidor valida el perfil y transmite las opciones a Ollama; no son modelos distintos. Métricas de tokens y duración si el motor las devuelve. Conserva la comprobación de disponibilidad y el historial único. Configuración de procesamiento local. Chat temporal utiliza equilibrado.
- Pruebas: 603/603 automatizadas. Chromium aislado con datos de ejemplo y almacenamiento simulado: apertura/cierre y geometría del menú en cuatro posiciones, selección del perfil. El adaptador HTTP se probó con respuesta simulada, no con un modelo descargado real. Pendiente validar en iOS/Safari físico y evaluar calidad de respuestas.

## Inicio

Respalda datos, detén el proceso anterior y utiliza la misma dirección y perfil del navegador. `npm i` y `npm start` para modo normal. Para IA, instala Ollama, abre el servicio y descarga un modelo compatible con tu equipo; ejemplo `ollama pull qwen2.5:3b`. En macOS: `KAIRUMI_MODEL=qwen2.5:3b npm start`. En el chat, Opciones > Comprobar motor. No se incluyen pesos de IA ni un servicio remoto; el modelo de ejemplo es opcional.
