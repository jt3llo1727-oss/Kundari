# Kundari 0.99.8 · Invitaciones, personalización y continuidad

Actualización desde 0.99.7. Se conservan las claves de almacenamiento, los espacios locales, las copias y la estructura de Supabase existentes. No borrar datos de Safari, ni reinstalar ni vaciar la base de datos. Conserva una copia de seguridad antes de publicar.

- Mi pequeño mundo → Mi mascota / Movimiento: conversación, pensamiento en nubecita o nota discreta. Preferencia persistente, sin modificar los estilos del chat de Kairumi. Se aplica a mensajes de mascota en pantalla, hábitat y widget.
- Actualización automática de la web: el nuevo código no muestra un botón de instalación. Comprueba novedades en segundo plano, guarda antes de activar y aplaza el cambio en editor, grabación, examen, concentración, otras pestañas activas o error de guardado. Al pasar por primera vez desde 0.99.7, el trabajador antiguo puede requerir cerrar y reabrir las pestañas de Kundari. No se cambian las claves de datos ni se borra IndexedDB. La continuidad real entre versiones en Safari y PWA instaladas todavía requiere prueba; no garantiza recuperación de datos no guardados o de almacenamiento eliminado por el dispositivo.
- Invita y gana: código y enlace personal; el invitado asocia el código antes de comprar. Tras conciliar manualmente la primera compra real y confirmada se conceden 3/7/15 días acumulados por 1/2/3 amigos; no se acreditan compras simuladas ni duplicados. Se utiliza finance950.json existente. No hay nuevos ingresos por los días gratuitos. El programa de Soles reales y retiros sigue pendiente.
- Invitaciones privadas: solo sesión de fundadora y clave administrativa; generar código de 7 o 15 días para el correo del invitado, canje único dentro de 15 días. Copiar código o enlace; no se envían correos automáticamente. La pantalla pública solo permite canjear. La verificación externa de correo no está habilitada; el código debe compartirse privadamente.
- Ajustes: separación adicional entre bloques y botones, tarjetas de códigos promocionales y educación/empresas con acciones laterales, ajuste de métricas de perfil y de navegación superior/continua inferior. Se conserva el Dock flotante. Ajuste monocromático del acceso a Kairumi en Acerca de.

## Publicación
Subir únicamente Kundari-actualizacion-0998.zip a Codespaces. Ejecutar:

```
unzip -o Kundari-actualizacion-0998.zip
git apply --check actualizar-0998.patch && git apply actualizar-0998.patch
node -p "require('./package.json').version"
npm test
npm run check
git add -u && git add CAMBIOS-v0.99.8.md public/message-style998.js tests/refinement998.test.mjs tests/refinement998_isolated.py
git commit -m "Kundari v0.99.8"
git push origin main
```

Render: Deploy latest commit si no hay despliegue automático; comprobar /healthz. Invitaciones requieren el modo Mercado Pago y acceso piloto que ya se configuraron: KUNDARI_FINANCE_PILOT=1, KUNDARI_PAYMENT_MODE=mp-review, KUNDARI_MP_LINKS_VERIFIED=1 (solo con los siete enlaces verificados), KUNDARI_MP_ACCESS_PILOT=1. No hace falta cambiar Supabase.

## Comprobaciones y límites
780 pruebas Node superadas, comprobación sintáctica completa y prueba de interfaz Chromium con datos simulados. Pruebas unitarias de emisión protegida, correo destinatario, canje único, expiración, niveles de referido y ausencia de ingresos por invitación; no se realizó ninguna transacción real. La prueba visual confirma el selector y su persistencia local, no una migración completa de un perfil de producción. Safari, sesiones de actualización entre versiones, la IA real, conciliación automática de Mercado Pago y recuperación de correo todavía requieren comprobación/configuración. No se han realizado cambios en el servidor real.
