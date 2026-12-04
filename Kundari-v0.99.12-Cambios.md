# Kundari v0.99.12 · Tu mente, tus reglas

Actualización acumulativa directamente desde 0.99.10 (no instalar 0.99.11 antes). Incluye CAMBIOS-v0.99.11.md y sus cambios de código. No cambia Supabase ni sustituye imágenes o mascotas. Mantiene cuentas, espacios, claves de almacenamiento y enlaces de cobro anteriores.

## Acceso desde enlaces compartidos
- Con `KUNDARI_PUBLIC_REGISTRATION=1` y `KUNDARI_CLOUD_MODE=account-pilot`, la portada pública (`/`, `/index.html`, con parámetros de enlace) admite GET/HEAD desde otros sitios y aplicaciones, incluso cuando un navegador integrado omite las cabeceras habituales. No permite solicitudes privadas de otros orígenes, incrustación en frames ni acceso a datos sin sesión. El modo privado sigue protegido. La corrección no garantiza funcionamiento en todos los navegadores integrados, ni evita restricciones de sus cookies o almacenamiento. Probar WhatsApp, correo y navegadores reales después de desplegar.

## Accesibilidad gratuita y opcional
- Ajustes → Accesibilidad cognitiva: baja estimulación, reducción de movimiento CSS, una tarea a la vez en el asistente, lectura espaciada, ocultación de determinados resúmenes, avisos amables del asistente, pausas configurables durante concentración y acceso opcional en Inicio. Se conserva el orden de widgets y las opciones existentes. No se solicita diagnóstico.
- Agenda → No sé por dónde empezar (también desde Ajustes): selección voluntaria de energía, recomendaciones locales de pendientes, microtareas editables, sesión de concentración de 5/25/45 minutos, retomar último apunte. Los pasos pertenecen a la tarea original; no cambian las fechas de entrega ni crean duplicados. El modo de energía baja reduce las sugerencias visibles, no altera toda la agenda.
- Vaciar mi mente: capturas sin fecha, conversión voluntaria a pendientes. Lectura por fragmentos de apuntes, con voz local si está disponible. Sin llamadas a OpenAI ni cargos. No analiza documentos adjuntos.
- Las pausas se comprueban durante una sesión activa con Kundari abierta; no son notificaciones remotas. No se implementan aún estimación de tiempo real vs. previsto, acompañamiento generativo adaptativo, perfil clínico, adaptaciones numéricas avanzadas ni auditoría completa de accesibilidad. No es tratamiento médico.

## Kiremi, perfil y membresías (incluye 0.99.11)
Conversación más sobria, saludos locales, autorización integrada y revocable en el chat, opción de apagar la nube desde el chat, resumen de actividad separado de la cartera y logo monocromático. Presentación de Free, Premium y Pro, Kairumi Esencial/Plus/Max para planes largos, recordatorios internos de vencimiento. Los nuevos planes y complementos aún no se pueden comprar; se conservan precios y cobros vigentes. No se amplían las cuotas reales (5 solicitudes por cuenta y 20 globales al día UTC). `KAIRUMI_FREE_PILOT=1` es opcional y no debe activarse sin revisar presupuesto. Avisos con aplicación cerrada, correo, push remoto, modelos alternativos y tarifas nuevas siguen pendientes. Véase el registro de 0.99.11 incluido.

## Verificación
- npm run check: correcto.
- Pruebas específicas de accesibilidad, Render y 0.99.11: 24/24. Incluyen enlaces externos, rechazo de solicitudes privadas cruzadas y acceso sin sesión.
- Suite completa: 798/799. La única discrepancia corresponde a una prueba de SVG con recursos gráficos anteriores utilizados para completar el ZIP de código reducido. No se modifica dicha prueba ni los recursos originales. Ejecutar las pruebas con los recursos auténticos en Codespaces antes de desplegar.
- No se ha validado en dispositivos reales, WhatsApp, Safari, Render o Supabase de producción. No se ha publicado esta versión. Las pruebas HTTP usan Supabase simulado. Validar persistencia y sincronización de las nuevas preferencias y tareas en cuentas de prueba.

## Instalación desde 0.99.10
```sh
unzip -o Kundari-actualizacion-09912.zip
git apply --check actualizar-09912.patch && git apply actualizar-09912.patch
node -p "require('./package.json').version"
npm run check && npm test
```
Revisar el diff y confirmar pruebas antes de publicar. No usar `git add .`.
```sh
git add -u && git add CAMBIOS-v0.99.11.md CAMBIOS-v0.99.12.md public/accessibility9912.js public/kairumi-local9911.js public/membership9911.js tests/accessibility9912.test.mjs tests/refinement9911.test.mjs
git commit -m "Kundari v0.99.12"
git push origin main
```
En Render, desplegar el último commit y verificar que `/healthz` indique `0.99.12`. Conservar `KUNDARI_PUBLIC_REGISTRATION=1`, el resto de variables y Supabase. Comprobar acceso desde WhatsApp con una cuenta independiente. No introducir claves de administración ni credenciales de prueba en GitHub.
