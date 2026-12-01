# Kundari v0.7.0 — Personalización avanzada
Tu mente, tus reglas.

Actualización acumulativa de v0.6. Exporta tu respaldo en Ajustes y conserva la carpeta anterior. Detén su servidor con Control+C, descomprime Kundari-v0.7.zip, abre Kundari-v0.7 en VS Code y ejecuta `npm start`. Recarga http://127.0.0.1:4173/ en el mismo navegador con Cmd+R. No borres los datos del sitio: se conserva la misma base IndexedDB y formato de respaldo.

## Estudio de diseño
- Ocho temas: Borgoña, Carbón, Salvia, Lavanda, Océano, Rosa antiguo, Sepia y Pizarra. El tema propio permite elegir acento, fondo y paneles; se rechazan combinaciones con contraste insuficiente para texto principal, secundario y acento sobre fondo/panel. No es una auditoría WCAG completa. Se guarda un tema personalizado por perfil y se puede volver a los temas incluidos.
- Seis colecciones: Medical Atlas, Dark Academia, Rose Study, Botanical, Midnight y Kundari clásico. En Diseño puedes ver una muestra, marcar favorita y crear una nueva nota con papel, acento, portada y bloques iniciales. En el editor, Diseño → Colecciones permite aplicar papel, acento y portada a una nota existente sin sustituir su texto. Los formatos de color aplicados manualmente al texto se conservan.
- Portadas independientes: Mis apuntes → Carpetas → Portada, o en el encabezado de cualquier nota → Portada. Selecciona un color, motivo y patrón, o una imagen PNG/JPEG/WebP de hasta 8 MB; la aplicación la convierte en JPEG de 800 × 450, recortada al centro. Una nota sin portada propia hereda la de su materia. Puedes quitar la imagen o recuperar la portada original.
- 22 stickers originales (10 anteriores y 12 nuevos), disponibles en Insertar → Stickers. Se insertan como PNG en el color de acento de la nota. También hay un catálogo de vista previa en Diseño.
- Se conserva el catálogo de 18 alias tipográficos, fuentes TTF/OTF importables, favoritas, plantillas guardadas y originales, las cuatro mascotas de Kiremi y sus preferencias de comportamiento. No se incluyen archivos de nuevas fuentes comerciales ni mascotas nuevas. No se modifica el logo corporativo.
- Las preferencias, portadas y favoritos se guardan localmente en el modelo existente y forman parte del respaldo. No hay sincronización ni pagos reales. Kairumi permanece pendiente. La apariencia personalizada no implica que todos los módulos y exportaciones adopten exactamente los mismos estilos: algunos conservan su identidad propia.

## Siguiente etapa
v0.8 organización académica; v0.9 comunidad y marketplace; v0.10 infraestructura y pagos reales; v0.11 perfeccionamiento; v0.12 Kairumi; v1.0 lanzamiento.

La documentación anterior permanece en README-v0.6.md y otros archivos de historial.
