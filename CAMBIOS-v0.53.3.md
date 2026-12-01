# Kundari 0.53.3 — Edición contextual y barra inteligente
Base acumulativa: v0.53.2. Puerto 4173 y almacenamiento existentes sin cambio.
- Barra compacta por pestañas: Inicio, Insertar, Diseño, Dibujar y Estudiar; acceso a herramientas completas mediante el icono de ajustes. Se reutilizan acciones existentes.
- Menú flotante de texto con negrita, cursiva, subrayado, tachado, color, resaltador, enlace y acciones de Kairumi. Ajuste al viewport y seguimiento del desplazamiento. El envío a IA conserva el mecanismo de autorización existente.
- Resaltador y color de texto: aplicación directa del último color desde las dos barras; selector superior con colores recientes, paleta, color personalizado y opacidad del marcador. Preferencias persistidas en el perfil; el marcador existente se conserva.
- Menú / existente con presentación modernizada y límites de pantalla. Acceso rápido a biblioteca tipográfica existente.
- Se conserva el mecanismo de fondos propios, papel, paginación, apuntes y materias.
- Versión de caché offline actualizada.
Validación: npm run check y npm test (584 pruebas). Chromium aislado con almacenamiento simulado: formato, marcador compartido, pestañas, acceso a herramientas completas, contexto de IA preparado sin enviar, acceso a fondo, menú dentro del ancho móvil. No se verificaron proveedores de IA reales, Safari físico, Apple Pencil, todos los 16 temas ni la persistencia real después de reiniciar. Queda pendiente perfeccionar el inspector lateral, miniaturas, maquetación libre avanzada y otras funciones del catálogo. No se publicó en Work.
