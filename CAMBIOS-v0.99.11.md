# Kundari 0.99.11 — Kiremi, Mi perfil y membresías

Base exacta: código 0.99.9 entregado por la fundadora + parche acumulativo 0.99.10. Solo código; conserva archivos gráficos, esquema de Supabase, cuentas, claves de almacenamiento, registro público configurable, datos y precios/enlaces de cobro existentes.

## Cambios disponibles
- Conversación: estilo original más sobrio, respuestas sin fondos recargados, burbuja de usuario discreta, acciones compactas, sin recibos de Soles por respuesta. Los estilos alternativos existentes se conservan. Un único historial, panel lateral y vista completa. No se implementa streaming remoto.
- Saludos, agradecimientos, despedidas y consulta exacta de pendientes de hoy se resuelven localmente, sin API, incluso si la nube no está disponible. No simulan una conversación generativa arbitraria. Las preguntas complejas siguen usando el modelo existente. No se descuenta dinero ni Soles por mensaje.
- Chat alojado: autorización de envío a OpenAI dentro de la conversación, válida durante la instancia de chat, revocable; interruptor local por cuenta para impedir nuevas solicitudes desde este chat. No afecta datos ni el resto de la aplicación. No es un apagado global de todos los módulos. Otras herramientas que usan su propia autorización conservan sus controles. El servidor mantiene consentimiento por solicitud, autenticación y límites. No se crean consultas automáticas adicionales.
- Cuota piloto sin cambios: cinco solicitudes de nube por cuenta al día y veinte globales (UTC), incluso para membresías existentes. `KAIRUMI_FREE_PILOT=1` habilita opcionalmente consultas de nube de cuentas gratuitas autenticadas, dentro de los mismos límites; por defecto sigue desactivado. Activar solo tras revisar presupuesto. La variable `KAIRUMI_CLOUD_AI=off` sigue siendo el apagado global de nube. No se han implantado cuotas escalonadas, varios modelos ni presupuesto monetario editable por fundadora.
- Mi perfil: métricas de apuntes, tarjetas de estudio y enfoque en una sección de actividad, cartera plegable con ganancias y Soles en otra. Las ganancias no se simulan como reales. Se preservan formularios, foto, estadísticas y administración. Logo original de fundadora y logotipo en Acerca de/membresía/menú móvil monocromáticos; en perfil negro en modo claro y blanco en oscuro, sin fondo temático. La barra lateral usa contraste del tema. No se modifican los iconos personalizables del sistema.
- Mi membresía: tabla y explicación de precios acordados. Premium diario/semanal/quincenal/mensual $29/$69/$99/$149; Pro propuesto $49/$139/$199/$299. Largos $399/$699/$1,199 con Kairumi Esencial y ampliaciones propuestas Plus +$59/mes y Max +$199/mes. Las nuevas opciones son informativas y no contratables todavía; no enlazan a Mercado Pago ni cambian las vigencias existentes. La prueba de tres días continúa voluntaria. No se promete IA ilimitada.
- Vencimientos: recordatorios de cuenta autenticada a 48 y 24 horas (plan diario a 4 y 1 horas), desde fecha vigente del servidor; acceso a Mi membresía, sin renovación automática. Campana interna, y aviso del dispositivo cuando exista autorización y la aplicación ejecute su comprobación. No hay entrega garantizada con la app cerrada, correo ni push remoto. Las futuras ampliaciones de IA necesitarán sus propias fechas y avisos.

## Validación
- npm run check: correcto.
- 6 pruebas nuevas correctas: intenciones locales, recordatorios, catálogo informativo, consentimiento revocable, configuración opt-in y protección de cuotas, separación visual y caché.
- Suite completa: 792/793. El único fallo es el mismo de v0.99.10: comparación de SVG antiguos recuperados para ejecutar pruebas. El ZIP de código no incluía los recursos gráficos exactos; no se modifican ni se oculta esa prueba. Ejecutar en Codespaces con sus recursos originales antes de desplegar. No se ha comprobado visualmente Safari, la aplicación real, Render, Supabase, pagos ni entrega externa de avisos.

## Instalación
Desde 0.99.10 limpia, subir Kundari-actualizacion-09911.zip a Codespaces, ejecutar:

```sh
unzip -o Kundari-actualizacion-09911.zip
git apply --check actualizar-09911.patch && git apply actualizar-09911.patch
node -p "require('./package.json').version"
npm run check
npm test
```

Si pasan las comprobaciones, revisar `git status --short` y `git diff`, después:

```sh
git add -u && git add CAMBIOS-v0.99.11.md public/kairumi-local9911.js public/membership9911.js tests/refinement9911.test.mjs
git commit -m "Kundari v0.99.11"
git push origin main
```

No usar `git add .` (hay ZIP/parches antiguos). Mantener todas las variables existentes de Render y el origen. Publicar el commit y comprobar `/healthz` y acceso público. No requiere SQL nuevo. Probar con una cuenta de prueba y comprobar que los saludos no consumen cuota, que el chat pide autorización una vez, que funciona la revocación y que el perfil se ve correctamente en claro/oscuro. No activar nuevos cobros ni ampliar IA hasta medir costos y verificar el flujo de pago completo.
