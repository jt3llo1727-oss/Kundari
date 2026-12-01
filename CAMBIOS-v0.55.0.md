# Kundari 0.55.0 · Kairumi · Paquete 07: Investigación

Base acumulativa 0.54.9. Puerto 4173. Cobros reales desactivados.

- Investigación web desde el chat único. Consulta explícita e independiente del mensaje privado, con confirmación antes de enviarla a Brave Search. El buscador no recibe automáticamente el apunte, imágenes ni recuerdos.
- Búsqueda de fuentes sin necesidad de Ollama. Referencias numeradas con enlaces, dominio, fecha de consulta y fragmentos del buscador. Los fragmentos no equivalen a lectura completa ni verificación de los artículos.
- Conservación de referencias al guardar respuestas y exportar materiales. Aviso de referencias numéricas fuera de la lista.
- Biblioteca: se elimina el árbol persistente del HTML de la barra lateral; se conserva únicamente en el desplegable de Biblioteca. Apuntes sin carpeta y materias/carpetas accesibles sin duplicarlos. No se incluye la lista de apuntes recientes. Se conserva la navegación normal de los demás módulos.

## Verificación
627 pruebas automáticas superadas; recorridos aislados de Chromium con almacenamiento y proveedores simulados: búsqueda explícita, fuentes y consulta combinada con IA; biblioteca en las cuatro posiciones del dock, ausencia del árbol fijo y cierre al retirar el cursor. No se verificaron Brave Search u Ollama reales ni dispositivos físicos.

Para activar búsquedas reales, configurar KAIRUMI_BRAVE_KEY en el entorno del servidor. Para generar respuestas con IA, configurar KAIRUMI_MODEL y arrancar Ollama. Mantener claves privadas fuera del código y del navegador.
