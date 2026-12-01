# Kundari v0.11.0 — Perfeccionamiento integral (primera ronda)
**Tu mente, tus reglas.**

Proyecto acumulativo construido sobre el ZIP completo v0.10.0. Se mantienen los módulos y el origen local `http://127.0.0.1:4173/`, así como IndexedDB `kundari-local-v1` y el formato de respaldo versión 1. No se requieren paquetes adicionales (Node >=18).

## Actualización
1. En la versión anterior, exporta tu respaldo desde Ajustes y conserva el ZIP anterior. Si usas cuentas piloto, conserva además una copia privada de `~/.kundari-data` con el servidor detenido.
2. Detén el servidor anterior (Control+C), descomprime el nuevo ZIP, abre la carpeta en VS Code y ejecuta `npm start`.
3. Recarga Safari en el mismo origen y perfil. No borres los datos del sitio. Usa una sola pestaña al editar o restaurar.

## Novedades
- **Papelera de notas**: desde el editor, A papelera; desde Mis apuntes o Ajustes, abre Papelera, recupera o elimina definitivamente. Conserva el documento completo, ID, historial y lienzos; al recuperar una nota cuya carpeta se eliminó, queda sin carpeta. No caduca automáticamente. No incluye eliminación de archivos de biblioteca, audio, tareas o tarjetas; estos conservan su comportamiento anterior. Los enlaces a una nota en papelera no funcionan hasta recuperarla. La papelera se incluye en los respaldos y copias privadas.
- **Verificar respaldo sin restaurar**: comprueba la estructura de registros básicos, IDs duplicados, presencia de los adjuntos y sintaxis base64; muestra el recuento de elementos sin cambiar el estado. No es una auditoría exhaustiva de todos los metadatos o del contenido de los archivos, ni una comprobación criptográfica. Al restaurar, se valida antes del reemplazo y se muestra el recuento. Se conserva la sanitización de HTML y la sustitución atómica de IndexedDB. La API piloto emplea el mismo validador. El respaldo previo independiente sigue siendo indispensable.
- **Diagnóstico local**: muestra recuentos de elementos, archivos referenciados que faltan, estado del guardado y estimaciones de espacio si el navegador las ofrece. Las cifras de almacenamiento corresponden al origen y no garantizan persistencia. No elimina ni repara datos automáticamente.
- **Indicador de guardado**: distingue guardando, guardado y error; avisa al salir cuando hay escritura pendiente o error (el navegador puede limitar el aviso). Si el estado almacenado no es válido, muestra un error en vez de abrir un espacio vacío que pudiera sobrescribirlo. El indicador no garantiza que el navegador no elimine sus datos posteriormente.
- **Accesibilidad**: foco visible en controles y respeto de la preferencia de movimiento reducido por CSS. No equivale a una auditoría WCAG completa.

## Límites y pendientes
Esta es una primera ronda de perfeccionamiento; no termina toda la lista histórica. No se agregó IA Kairumi, ni pagos reales, ni sincronización automática, ni nube desplegada. Sigue pendiente verificar Safari, IndexedDB en el flujo completo, service worker en navegador real, uso concurrente de pestañas, micrófono, Whisper y accesibilidad integral. No uses cuentas piloto para datos clínicos identificables. Las notas restauradas desde respaldo se sanitizan y algunos estilos avanzados podrían cambiar. El validador admite los respaldos antiguos con registros básicos válidos; si rechaza una copia, conserva el original y no borres los datos del sitio. No recupera archivos ya eliminados antes de esta versión.

## Verificación
`npm run check`; `npm test` (160/160); `python tests/reliability_isolated.py`, `study_isolated.py`, `ink_isolated.py`, `account_isolated.py` (Chromium, almacenamiento simulado; transporte de cuenta simulado). Ver PRUEBAS-v0.11.md. Documentación previa de servidor y cuentas: README-v0.10.md. Próxima etapa de la hoja de ruta: v0.12 Kairumi; completar los pendientes y validar la aplicación antes de v1.0.
