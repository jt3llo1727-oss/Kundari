# Kundari 0.28.17 — Notebook & Editor Experience
Base: archivo completo v0.28.16. Mismo servidor y ruta local.

- Notebook Studio se abre al pulsar + Cuaderno; crea la primera página y su diseño solo al confirmar. Salir sin guardar tras editar requiere confirmación.
- Pauta predeterminada 5 mm para cuadrícula/puntos y 7.4 mm para rayado. Grosor inicial 0.5 px e intensidad 32%; las preferencias existentes se preservan. La vista previa utiliza escala de página y líneas finas visibles. Estilo estudio reutiliza la hoja rayada con margen.
- Recuadros individuales de apuntes con icono y texto horizontal y menú contextual; sangría de subpáginas.
- Más herramientas mantiene grupos existentes y mejora su apariencia. Acceso directo a favoritos y reordenamiento ya existente.
- Comunidad: 30 plantillas oficiales gratuitas originales y editables, independientes de los ejemplos opcionales. Son estructuras básicas HTML; no hay publicación remota real.
- Cierre por clic exterior de notificaciones, menú contextual y galería visual; cierre de selector de color y barra expandida. Formularios de edición no se cierran al pulsar fuera; protección específica de Notebook Studio y edición de hojas existente. No se ha auditado todo diálogo de la aplicación.
- Focus: temporizador local con registro de sesiones completadas. Estricto es preparación explícitamente sin bloqueo de apps. No concede dinero real. Política provisional: $0.03 MXN / 30 minutos estrictos verificados, únicamente plan mensual y próxima renovación, no transferible ni acumulable entre ciclos. Planes largos y límites pendientes. Requiere app/extensión con permisos, validación del servidor y facturación real antes de activarse. No existe comprobación de actividad de otros dispositivos.

## Validación
- npm test: 272/272; npm run check satisfactorio.
- Chromium con módulos reales y almacenamiento simulado: temas de acceso, creación desde Studio y persistencia de papel, fila horizontal, apertura de herramientas y favoritos, 30 tarjetas Comunidad, modo estricto de preparación, fin de sesión simulado acelerando el reloj, saldo $0 y clic exterior en notificaciones. Sin errores JS observados durante esta prueba.
- Pendiente: Safari, IndexedDB real, cancelar/recuperar en todas las ventanas, adquisición de plantillas y sincronización con cuentas en entorno real, visualización de todos los tipos de papel y alineación mixta en editor y exportación. No replica exactamente toda la composición de la referencia visual aprobada.
