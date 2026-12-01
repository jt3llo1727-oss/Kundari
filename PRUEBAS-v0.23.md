# Verificación v0.23
- npm run check: comprobación sintáctica de módulos.
- npm test: 226 pruebas (221 anteriores y 5 nuevas). Pruebas HTTP reales sobre directorio temporal, cuentas distintas, origen/sesión, privacidad, voto idempotente concurrente, moderación, invitación y aceptación, cotización privada, publicación y descarga gratuita, validación de símbolos y colores.
- python tests/connect_isolated.py: Chromium con código UI real, almacenamiento y respuestas API simulados. Inicio limpio, navegación, voto, cotizador, seis iconos y restauración.
- No se comprobó Safari, IndexedDB real, Ollama real ni despliegue público. No se realizó auditoría de seguridad. La referencia gráfica se incluye; los iconos son recreaciones SVG.
- Para verificar localmente: abre dos perfiles de navegador distintos, registra dos cuentas, crea una propuesta en A con permiso de publicación, apruébala con clave administrativa, vota en B, vuelve a cargar en A y confirma un voto. Comprueba que una propuesta privada no aparece en B, que las invitaciones requieren aceptación, y que la restauración de una copia se hace solo con autorización y tras respaldo.
