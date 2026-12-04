# Revisión previa al lanzamiento · 0.99.55

| Área | Estado comprobable / siguiente paso |
| --- | --- |
| Membresías | Free/Premium en piloto previo; comparador Pro y cuotas de texto configurables. Falta centralizar todos los permisos y comprobar cambios de plan con pagos reales. Pro no comercializado. |
| Kairumi Studio | Cuotas mensuales, presupuestos y registro de consumo calculado. Falta conciliación de facturas y métricas fiables de todos los servicios. |
| Seguridad | Pruebas automatizadas de permisos existentes y nuevas validaciones de presupuesto. Falta auditoría de seguridad independiente y eliminación integral de cuenta en servidor, incluida revisión de datos asociados. |
| Sincronización | Se conserva la arquitectura de copias por partes y recuperación de conflictos de 0.99.31. Se añade información de tamaño. Falta probar concurrencia y recuperación en Supabase/Render reales. |
| Almacenamiento | Límite técnico de respaldo existente; cuotas comerciales 500 MB/10 GB/30 GB y retención comercial todavía no aplicadas. No bloquear la lectura o exportación de datos existentes. |
| Rendimiento | Sin mediciones comparativas de latencia, memoria ni batería en esta entrega. Pendiente pruebas con bibliotecas grandes y virtualización donde corresponda. |
| Accesibilidad | Ajustes de foco y formulario de Studio; falta auditoría completa de lectores de pantalla, contraste y teclado. |
| IA | Piloto de texto desactivado por defecto. Streaming real, audio, recuperación multiproveedor y facturación por modelo pendientes. |
| Colaboración | Piloto por revisiones, no edición simultánea en tiempo real. |
| Pagos | Conservar Mercado Pago web y revisión existente. No activar compras Pro, ampliaciones, tienda ni retiros sin validación económica y técnica. |
| StoreKit 2 | No implementado. Falta proyecto nativo, catálogo App Store Connect, validación de transacciones y notificaciones del servidor, restauración, vencimiento y reembolso, pruebas Sandbox/TestFlight, verificación de reglas vigentes. |
| iOS | Falta comprobar notificaciones nativas, áreas seguras, teclado, Apple Pencil, permisos, eliminación de cuenta, accesibilidad y comportamiento en dispositivos reales. |

## Despliegue de prueba
1. Conservar copia de código y respaldos de usuarios; usar una rama y un entorno de pruebas separados. No reemplazar datos de producción con datos de prueba.
2. Ejecutar `npm run check && npm test`, luego `npm start` en el puerto 4173. Revisar `CAMBIOS-v0.99.55.md`.
3. Para sincronización por partes, conservar las variables y tablas de `deploy/SINCRONIZACION-9931.md`. No volver a una versión que no pueda leer las copias por partes.
4. Si se decide activar el piloto de IA, revisar `CAMBIOS-v0.99.39.md` y `deploy/supabase9939.sql`; comprobar la allowlist vigente con las migraciones posteriores de colaboración. No ejecutar migraciones antiguas fuera de orden. Configurar secretos únicamente en Render y las tarifas de entrada/salida reales en micro-MXN. No copiar credenciales al repositorio. El presupuesto inicial es 300 MXN mensuales/30 diarios. Mantener una sola instancia; las reservas no son transacciones distribuidas. No activar hasta validar tarifas y cuotas.
5. Para colaboración consultar `deploy/PILOTO-9941.md`. Los cambios de esta entrega no requieren otra migración.
6. Probar con cuentas de prueba: Free, Premium vigente, Premium vencido, fundadora y cuenta no autorizada; verificar lectura y exportación de apuntes, copias, cuotas, cambios de plan y revocación de sesiones. Probar Safari en iPhone/iPad/Mac y desconexión/reconexión.
7. No presentar esta versión como lista para publicación comercial hasta cerrar los bloqueos. Validar los requisitos vigentes de Apple y las condiciones económicas antes de habilitar compras digitales.
