# Kundari v0.35.7 · Refinamiento visual

Base acumulativa: v0.35.6. Se conserva el modelo de datos, el lector, el editor y el diseño de carpetas existente.

- Registro sin selector duplicado de temas; bienvenida simplificada.
- 16 temas, cinco muestras de color y distribución adaptable; ocho columnas en escritorio amplio. Jade es el nuevo tema.
- Notificaciones: filtro Sin leer, controles separados, una configuración y barra de marcado.
- Inicio independiente, posición configurable en el menú, orden de secciones editable, acceso a la conversación existente de Kairumi, panel Mi día y actividad semanal basada en los datos guardados.
- Mi biblioteca: acceso común a materias/carpetas, apuntes y archivos, mediante tres pestañas; las rutas internas se conservan.
- Creación de materias: vista previa de la carpeta original ampliada, galería de símbolos abierta, selectores de color con hexadecimal y sin vista previa duplicada.
- Conoce a Kiremi: tarjetas de mascotas con retratos ampliados. Cerbero conserva su ilustración y animación anterior; su rediseño artístico integral y el rig 3D no están incluidos.

## Verificación
- 459 pruebas Node aprobadas; se actualizaron las aserciones de versión de caché, número de paletas y texto de bienvenida.
- El servidor respondió a una solicitud HTTP local. Chromium bloqueó la navegación local y la navegación de prueba interceptada; no se verificó el flujo visual completo ni dispositivos físicos.
- El acceso de Inicio a Kairumi abre el chat existente, no es un compositor independiente. La unificación de biblioteca es de navegación, no una migración de almacenamiento.

## Ejecutar
Descomprimir, abrir terminal en la carpeta del proyecto y ejecutar `npm start` (Node 18+). Abrir http://127.0.0.1:4173/. Para Kairumi local, conservar la configuración de modelos instalada previamente. Respaldar los datos antes de sustituir la carpeta de trabajo.
