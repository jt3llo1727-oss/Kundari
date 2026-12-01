# Kundari 0.55.6 — Kairumi, paquete 13

- Inicio local: si Ollama ya tiene `qwen2.5:3b`, `npm start` lo detecta. Una configuración explícita `KAIRUMI_MODEL` tiene prioridad; una cadena vacía desactiva la detección.
- `npm run start:ia` y `npm run start:ia:cel` preparan el proveedor local, descargan el modelo si falta e inician el servidor. La descarga requiere Internet y espacio. Ollama no viene incluido; instalar desde https://ollama.com/download. Si el puerto está ocupado, detener el servidor anterior primero.
- Al iniciar por estos comandos se solicita una respuesta de prueba al mismo endpoint del chat. El diagnóstico de Kairumi incluye un botón independiente para repetir la prueba; no se envían apuntes ni historial. Si falla, no se informa éxito.
- No se habilitan APIs privadas en HTTP por Wi-Fi. La vista móvil continúa sin IA, cuentas ni sincronización. No exponer el puerto a Internet. No se activan pagos.
- El modelo local de 3B es una primera opción de prueba; no garantiza calidad académica ni fiabilidad clínica. La activación en la Mac y la evaluación de personalidades, memoria y calidad con un modelo real quedan pendientes.
- Pruebas en el entorno de desarrollo: 648 pruebas Node superadas, comprobación de sintaxis correcta. El proveedor de IA de las pruebas es simulado; Ollama no está instalado aquí. Se comprobó que el activador informa que falta instalarlo en lugar de generar respuestas ficticias.
