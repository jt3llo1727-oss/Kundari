# Kundari v0.31.12 · Professional Experience

Base acumulativa: v0.31.10. No se modifica el esquema de IndexedDB ni las mascotas/IA.

## Cambios
- Pestañas visibles en el editor; orden estable, hasta 12 apuntes abiertos; se filtran IDs inexistentes.
- Consulta lateral o flotante de apuntes en solo lectura, conservada durante la sesión y al alternar apuntes. TXT, imágenes raster y PDF (visor nativo dependiente del navegador). Otros formatos: descargar original. Se liberan las URL de objetos al cerrar o cambiar de vista. Los archivos de texto se previsualizan hasta 300 KB.
- Exportación conjunta Markdown desde Documento y exportación o Ajustes > Mis datos. No cambia los originales; los objetos complejos se simplifican.
- Respaldo completo: prevalidación de estructura y archivos antes de descargar. Solicitud explícita de persistencia al navegador (puede denegarse). Se elimina una escritura redundante al abrir apuntes.
- Caché nueva; seis pruebas antiguas actualizan únicamente el identificador literal de caché.

## Pruebas
- `npm run check`: correcto.
- `npm test`: 357/357.
- `python tests/professional312_browser.py`: correcto con almacenamiento simulado. Pestañas, panel lateral y flotante, TXT que se conserva al cambiar de apunte, descarga conjunta Markdown con texto de ambos originales.
- `python tests/professional312_storage.py`: intento de IndexedDB real bloqueado por el entorno (`ERR_BLOCKED_BY_ADMINISTRATOR`). No se declara aprobado.

## Pendientes
PDF nativo, Safari y dispositivos físicos, IndexedDB real, pruebas de rendimiento con documentos grandes, sincronización, nube, pagos, exportación fiel de composiciones a PDF/Word, paginación automática y lienzo libre independiente. La ventana flotante se redimensiona en escritorio pero no es una ventana nativa independiente. El panel de consulta no permite editar el segundo documento. No es una certificación de fiabilidad comercial.
