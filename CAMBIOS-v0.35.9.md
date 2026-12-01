# Kundari 0.35.9 · Widget Studio

Base acumulativa: 0.35.8. Mismo origen local http://127.0.0.1:4173/ y base IndexedDB existente. No se borran documentos, carpetas ni otros datos. La distribución de Inicio adopta el nuevo diseño predeterminado hasta que se guarden preferencias en Personalizar; las preferencias antiguas se conservan en el perfil.

- 16 temas, cada uno con cinco muestras y miniatura visual. Cuatro columnas en escritorio, dos en móvil.
- Buscador superior independiente, campo de Kairumi vinculado a la conversación existente, tarjetas simétricas Mi día y Tu progreso, tres acciones rápidas.
- Biblioteca y apuntes recientes ya no aparecen de forma predeterminada en Inicio; son widgets opcionales y su contenido permanece accesible.
- Galería visual de 18 widgets: activar, quitar, cambiar tamaño (P/M/G; Kairumi M/G), tono, reordenar con arrastre o flechas, restablecer y guardar. Se guardan preferencias en el perfil local. Los datos se obtienen de funciones existentes; el usuario puede cambiar fecha objetivo, frase y meta desde Personalizar.
- Diseño de carpetas, notificaciones y contraseña de la base conservados.

## Verificación
- `npm run check`: correcto.
- `npm test`: 466 pruebas aprobadas.
- Chromium aislado: código y CSS reales, almacenamiento simulado, 1440×1050 y 390×844; temas (16, 80 muestras, cuatro columnas), medidas iguales de paneles, galería (18), selección, tamaño, orden, guardado simulado, restablecimiento y ausencia de desplazamiento horizontal móvil comprobados. Sin errores JS en ese recorrido.
- Limitaciones: la navegación HTTP quedó bloqueada por el entorno; no se verificaron Safari, iPad físico, IndexedDB real ni la conexión IA en esta prueba. El rediseño artístico de Cerbero sigue pendiente. Las capturas son del render aislado, no de una instalación real.

## Ejecutar
`npm i`

`KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start`
