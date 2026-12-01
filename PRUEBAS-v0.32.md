# Kundari v0.32 — Alpha Preparation

Base acumulativa: v0.31.13. Versión npm 0.32.0, interfaz v0.32. El origen de trabajo, IndexedDB y datos de cuentas conservan sus rutas. Esta entrega es preparación para pruebas internas; no es una Alpha certificada ni una publicación comercial.

## Cambios
- Diagnóstico local en Ajustes > Mis datos: comprueba estructura en memoria y en almacenamiento, archivos declarados faltantes, apuntes sin carpeta existente, carpetas con superior faltante o ciclos, y pestañas antiguas. Es de solo lectura; un vínculo antiguo no equivale necesariamente a corrupción.
- Restauración y operaciones de almacenamiento: se instalan los manejadores antes de emitir las solicitudes; se aborta la transacción si una solicitud falla sincrónicamente. No se declara éxito hasta `oncomplete`. El esquema y el contenido anterior no se migran.
- Modo sin conexión: la instalación del service worker solicita recursos principales con recarga de caché HTTP. Los recursos del núcleo se sirven desde la caché de su versión; no se fuerza activación sobre sesiones abiertas. Los recursos opcionales (incluyendo motor PDF externo) y API no tienen garantía offline. Cerrar todas las pestañas y reabrir tras actualizar para activar el nuevo worker. No borrar datos del sitio.
- Novedades recientes, versión y nota de preparación actualizadas. Kairumi, Kiremi, mascotas, plantillas y distribución del editor sin rediseño.

## Evidencia de pruebas
- `npm run check`: correcto.
- `npm test`: 367/367 (361 anteriores y seis nuevas). Seis pruebas antiguas actualizan exclusivamente el identificador literal de versión de caché; conservan la revisión de recursos. Nuevas pruebas: diagnóstico sin mutar estado, solicitud con fallo sincrónico, confirmación al completar transacción, aborto, existencia de cada recurso principal de caché, y enrutamiento de caché/API en entorno simulado.
- `python tests/alpha32_browser.py`: correcto en Chromium aislado con almacenamiento simulado. Comprueba diagnóstico en estado válido y con referencias antiguas, sin cambiar el contenido.
- Servidor Node en puerto temporal 48132 y directorio temporal: HTTP 200 para inicio, app.js, alpha32.js, sw.js, styles.css, manifest, icono, estado de cuenta. La batería Node incluye pruebas de autenticación y revisiones de copias privadas.
- `python tests/professional312_storage.py`: navegación bloqueada por el administrador del entorno (`ERR_BLOCKED_BY_ADMINISTRATOR`), no se certifica IndexedDB real. Las pruebas de rollback y service worker son simuladas, no prueba física de almacenamiento ni funcionamiento offline.

## Lista de aceptación para pruebas internas
1. Respalda apuntes y conversaciones por separado, y copia privada de los datos del servidor con este detenido. No uses documentos insustituibles para probar una restauración.
2. Crea un apunte de prueba, escribe, cambia de pestaña y reabre; verifica que los cambios se conservan tras cerrar y abrir el navegador.
3. Importa un TXT y una imagen, exporta un respaldo, verifícalo y restaura únicamente en un perfil de navegador de prueba; confirma el contenido y adjuntos.
4. Abre el diagnóstico local. Confirma que no aparecen archivos faltantes inesperados. No borres datos para eliminar una alerta.
5. Prueba las cuatro modalidades, texto largo, imágenes, tablas y bloques interactivos, exportación a PDF/Word y vista de las 30 plantillas. Compara resultado con el original.
6. Cierra todas las ventanas de Kundari tras actualización, abre nuevamente y comprueba la versión. Después de cargarla en línea, prueba el núcleo sin red; no presupongas funcionamiento de funciones que necesitan IA, servidor o lectores externos.
7. Prueba Safari, iPad, iPhone y Windows con tamaños de pantalla reales, teclado, Apple Pencil y gestos. Prueba Ollama real por separado.

## Bloqueadores antes de Alpha estable / beta
- Validación IndexedDB real, restauración en fallo real y pérdida de energía, funcionamiento offline real y actualización desde caché anterior, conflictos de edición simultánea en varias pestañas (usar una sola ventana de edición por ahora).
- Paginación automática, lienzo libre independiente, fidelidad avanzada de Word/PDF, plantillas e ilustraciones: pendientes acumulados, no corregidos en esta entrega.
- Rendimiento con documentos grandes y compatibilidad física; pruebas integrales de interfaz y accesibilidad.
- Ollama real, proyecto independiente KAIRUMI Core, generación de imágenes, animaciones de mascotas en dispositivos reales.
- Nube pública, sincronización, cobros, recuperación de contraseña, seguridad y privacidad de producción. No publicar el servidor piloto en Internet.

## Inicio
Node >=18. Detén el servidor anterior, descomprime el proyecto, conserva http://127.0.0.1:4173/ y el mismo perfil de navegador. `npm start` para uso local; con modelos Ollama instalados: `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`. No elimines datos del sitio. Si la interfaz aún indica una versión anterior, cierra todas las pestañas de Kundari y vuelve a abrir.
