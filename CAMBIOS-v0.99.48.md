# Kundari 0.99.48-r1 — Estudio de apariencia
Base: compilación acumulativa 0.99.47-r1. Actualización incremental de código; no migra ni borra apuntes, cuentas o bases de datos.

## Cambios
- Preferencias de apariencia normalizadas, colores compartidos por defecto en navegación, controles independientes, botones de acción claros/oscuros y fondo ambiental con barra integrada opcional.
- Estudio de apariencia en Ajustes con categorías, controles de barras, dock, superficies, densidad, fuentes, iconografía y movimiento; los cambios se aplican en la interfaz real como borrador, Aplicar guarda y Cancelar restaura.
- Combinaciones de apariencia guardables, duplicables, renombrables y eliminables; opción local por dispositivo. Se reutilizan las galerías y los renderizadores de la versión anterior. Los estilos de la aplicación no cambian las fuentes de documentos.
- Ajustes categorizados y buscador; pegado inteligente en preferencias del editor; contenedor de membresía.
- Miniaturas de apuntes con fondo exterior a partir de backdrop315 y hoja independiente. No se modifica el documento ni el generador de marmoleado existente.
- Conservación de herramientas editoriales, seis categorías, colaboración y sincronización. Se refuerza el bloqueo de IA de nube en el servidor y de accesos de chat, plantillas y transcripción desde la interfaz para Free; no se habilitan pagos ni nuevas cuotas.
- Versiones y caché actualizadas; la prueba de enlace de módulos utiliza stdout sin códigos de color manteniendo la comprobación original.

## Resultados y límites
- npm run check: correcto; npm test: 939 pruebas, 938 aprobadas, 0 fallos, 1 omitida (ya omitida en la base).
- Se añadieron siete pruebas de lógica de apariencia y un guion de navegador. El guion de navegador no se pudo ejecutar: Chromium no está disponible en el entorno. No hay capturas verificadas de esta compilación ni certificación visual en Mac, iPad o iPhone físicos.
- Las pruebas automatizadas no acreditan todas las combinaciones arbitrarias de fondos, contraste y superficies, ni la persistencia real entre dispositivos o una cuenta de producción. La protección comercial completa de endpoints y las cuotas diferenciadas siguen fuera del alcance de 0.99.48. No afirmar que todos los controles han sido validados visualmente.
- Entrega candidata para probar en una rama, antes de desplegar en producción. Las funciones Origen/Celestial, mascotas nuevas, cuotas definitivas y rediseño móvil integral siguen pendientes de sus propias versiones.

## Instalación
Extraer instalar.py del ZIP y ejecutarlo desde la raíz de 0.99.47. Comprueba hashes antes de modificar código, crea un respaldo de los archivos cambiados en ~/.kundari-code-backups y deja una lista exacta para git add. No usar git add . ni borrar caché de datos.

## Refinamiento R3
- Categorías de apariencia seleccionables, galerías visuales, acciones de guardado superiores.
- Vista previa por dispositivo, opacidad real del dock, controles y estilos coherentes.
- Se conserva el editor y los datos; revisión en rama prueba-09948.
- Pruebas en Chromium con datos aislados, no dispositivos físicos.
- R3: Aplicar conserva la sección activa, sin volver a montar el estudio.
- Validación final: npm run check correcto, 941 pruebas, 940 correctas, 0 fallidas, 1 omitida.
- Chromium: PASS; anchos 320, 390, 834, 1024 y 1440 px; colores, cancelación, guardado y miniatura exterior.
- No verificado en dispositivos físicos, ni sincronización entre cuentas reales. Render permanece en 0.99.47 hasta la aprobación.
