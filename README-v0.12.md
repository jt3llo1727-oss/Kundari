# Kundari v0.12.0 — Kairumi (primera integración)
**Tu mente, tus reglas.**

Proyecto acumulativo sobre el ZIP completo de v0.11. Se mantienen los módulos anteriores, el origen `http://127.0.0.1:4173/`, IndexedDB `kundari-local-v1` y los respaldos versión 1. Node >=18. No se requieren paquetes npm adicionales.

## Actualización normal (sin IA)
Exporta tu respaldo desde Ajustes en la versión anterior y conserva el ZIP. Si usas cuentas piloto, guarda una copia privada de `~/.kundari-data` con el servidor detenido. Detén el servidor (Control+C), descomprime el ZIP, abre la carpeta en VS Code y ejecuta `npm start`. Recarga Safari en el mismo origen y perfil. No borres los datos del sitio. Usa una sola pestaña al editar o restaurar. Kairumi estará desactivado; el resto de la app sigue disponible.

## Activar Kairumi en Mac (opcional)
1. Instala Ollama desde https://ollama.com/ y ejecútalo. Si usas la instalación CLI, inicia `ollama serve` en otra terminal cuando no esté ya activo. Usa un modelo descargado localmente, no un modelo cloud/remoto; para garantizar que la inferencia se queda en tu equipo, mantén Ollama en modo local sin acceso a servicios remotos. No expongas su puerto a la red.
2. Ejemplo de modelo compacto: `ollama pull qwen2.5:3b` (requiere internet para descargarlo inicialmente, espacio y RAM disponibles). Comprueba el nombre con `ollama list`. Es una sugerencia, no una selección de modelo ya verificada en esta entrega. La calidad de los resultados depende del modelo.
3. Detén el servidor Kundari anterior y, dentro del proyecto, ejecuta:

```bash
KAIRUMI_MODEL=qwen2.5:3b npm start
```

4. Abre `http://127.0.0.1:4173/`, selecciona Kairumi en el menú o desde Kiremi y realiza una consulta de prueba. El estado «Configurado» indica que se ha definido el nombre del modelo, no que Ollama haya respondido. Si hay error, revisa que Ollama esté en ejecución y el modelo descargado. Para desactivar la IA, reinicia Kundari sin KAIRUMI_MODEL. En Windows PowerShell puedes usar `$env:KAIRUMI_MODEL='qwen2.5:3b'; npm start` y luego `Remove-Item Env:KAIRUMI_MODEL` para retirar la variable.

## Herramientas
- Consultas de una sola interacción, resúmenes, explicación y guías. Selecciona un apunte, transcripción o pega texto. Revisa y modifica el texto que se enviará. Puedes guardar la respuesta como **nota nueva** (texto plano con párrafos) o copiarla. Nunca reemplaza el apunte original.
- Flashcards y preguntas de opción múltiple con explicación: pide entre 1 y 20, comprueba la salida en vista previa y guarda en Estudio. Puedes asignar materia; si seleccionaste un apunte, se vincula su ID. La IA puede devolver menos elementos, errores de formato o respuestas incorrectas. No se añaden materiales sin pulsar Guardar material revisado. Puedes corregir las tarjetas y preguntas posteriormente en Estudio.
- Kiremi conserva sus mascotas y extracción local de ideas sin IA; tiene un enlace al espacio Kairumi. No se modifica su animación ni comportamiento.

## Privacidad y límites
El servidor Kundari solo llama a `http://127.0.0.1:11434/api/chat`, sin claves comerciales, destinos configurables ni descargas automáticas. Se envía el texto visible y la pregunta, no todos los documentos. La API piloto solo se habilita al escuchar en loopback, verifica Host/Origin, aplica un límite de tamaño, una solicitud a la vez y timeout de 180 segundos; no es una auditoría de seguridad. La privacidad final depende de la configuración de Ollama y del modelo que selecciones. No incluyas información clínica identificable, y no uses respuestas como única fuente clínica. No hay cobros de API dentro de Kundari; el uso local consume almacenamiento, memoria, electricidad y recursos de tu equipo.

Límite de entrada 24 000 caracteres y pregunta 2 000; contexto configurado en 8192 tokens y salida máxima 4096 tokens (el modelo puede tener otros límites). Divide documentos largos en secciones; algunos textos pueden superar su contexto aunque cumplan el límite de caracteres. No hay conversación multivuelta, búsqueda web, análisis directo de imágenes/PDF/audio, OCR, recuperación semántica de toda la biblioteca, procesamiento en segundo plano ni motor comercial en nube. Puedes usar texto de PDFs o documentos importados a notas; para audio, utiliza transcripciones existentes. La respuesta solo se conserva si la guardas; cancelar la espera no garantiza detener la inferencia de Ollama. La IA no es un modelo entrenado por Kundari: Kairumi es la capa de integración educativa sobre un modelo externo local.

## Pruebas y pendientes
`npm run check`, `npm test` (167/167); prueba de API con motor simulado y prueba aislada Chromium (`python tests/kairumi_isolated.py`) con almacenamiento y transporte simulados. Se repitieron pruebas aisladas de papelera, estudio e ink. No hay Ollama instalado en el entorno de pruebas: falta inferencia real en Mac, Safari, IndexedDB y rendimiento con archivos largos. Ver PRUEBAS-v0.12.md. Documentación anterior: README-v0.11.md y README-v0.10.md. Aún faltan los pendientes comerciales: nube desplegada, pagos, seguridad y validación de todos los módulos antes de v1.0.
