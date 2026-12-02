# Kundari v0.70.0 · Preparación de beta privada

Base: v0.65.0. No se modifican las cuentas, los apuntes, la configuración de sincronización, las cuotas de IA ni los pagos. El acceso privado existente de Render se conserva; no se habilitan registros públicos ni cobros.

## Revisión voluntaria
Desde Mi perfil / Ajustes → Acerca de → Beta privada, abre el panel de revisión. Contiene 15 comprobaciones: navegación, editor, respaldos, estudio y agenda, IA, móvil, Kiremi, plantillas, sincronización, pagos de prueba, aislamiento de cuentas, conflictos, personalización, conversaciones y acceso sin conexión. Usa datos y cuentas ficticias. Los servicios no activados se marcan «No disponible», no «Correcto».

El progreso, la gravedad P0–P3 y los resultados se guardan en este navegador, por versión. Los informes v2 se descargan voluntariamente en JSON; no se envían al servidor. No incorporan automáticamente apuntes, historial, contraseñas ni identificadores de cuenta. Revisa el comentario libre antes de compartir. No se importan automáticamente informes de versiones anteriores. P0/P1 indica detener el piloto y avisar a la persona responsable; una revisión individual completa no certifica el producto.

## Antes de invitar estudiantes
1. Respalda tus datos y comprueba restauración en un entorno aislado. Actualiza desde v0.65.0; verifica el despliegue privado HTTPS y el estado de los servicios.
2. Comprueba con cuentas ficticias separadas que no se mezclan datos. Prueba Mac, iPhone/iPad y Android/Windows disponibles, incluyendo Safari físico. Verifica conflictos, guardado y recuperación.
3. Revisa los avisos de privacidad y los canales de soporte antes de incorporar participantes reales. Empieza con 3–5 adultos voluntarios de confianza; no compartas credenciales de cuentas, usa acceso privado autorizado. Los participantes deben usar contenido ficticio, nunca expedientes clínicos ni documentos personales.
4. Conserva los pagos desactivados. La IA remota sigue siendo opcional, desactivada por defecto, con cuotas piloto existentes; activarla puede generar costes para la fundadora. Comprueba los límites y configura el presupuesto del proveedor antes de activarla.
5. Reúne los JSON por un canal privado acordado. No hay recopilación central ni invitaciones automáticas. Detén el piloto ante pérdida/exposición de datos, cobro indebido o funciones esenciales bloqueadas. Corrige y vuelve a probar.

## Actualización
```sh
git apply --check Kundari-v0.70.0.patch.txt && git apply Kundari-v0.70.0.patch.txt && git status --short
npm run check
npm test
```
No hay migración nueva de Supabase. Las migraciones/configuraciones pendientes de v0.60.0 y v0.65.0 siguen siendo necesarias si deseas activar esos servicios. No se ha publicado ni validado el despliegue real. Esta entrega prepara el piloto, no lo inicia.
