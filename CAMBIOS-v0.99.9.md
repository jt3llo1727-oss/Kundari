# Kundari 0.99.9 · Plan gratuito, bienvenida e invitaciones personales

Base: 0.99.8. Se conserva todo lo de la versión anterior (actualizaciones automáticas diferidas, preferencias de Kiremi, invitaciones y datos). El servidor consulta vigencias reales para la IA en nube y no concede acceso por simulaciones. Cuenta nueva = plan gratuito; apuntes, biblioteca y herramientas locales siguen disponibles. El recuadro «Volverme Premium» se presenta al intentar enviar una consulta a Kairumi desde el chat sin vigencia, antes de consentir el envío de contenido al proveedor. La prueba de tres días exige confirmación voluntaria; no se inicia al registrar una cuenta. La cuenta de fundadora conserva acceso.

Kiremi pregunta en Inicio por el nombre preferido; se puede omitir, editar en Mi perfil y autorizar explícitamente el uso del apodo en respuestas de IA. Los saludos locales y la bienvenida del chat usan el apodo sin cambiar el nombre de acceso. La preferencia se incorpora al perfil existente, sin borrar datos.

Invita y gana → Invitaciones privadas (solo fundadora autenticada con clave administrativa): código y enlace personal de 7 o 15 días, un solo uso, correo destinatario, canje dentro de 15 días. Importe 0 para regalar. Para un precio especial inferior al normal, crea un enlace de precio especial en Mercado Pago fuera de Kundari, verifica el pago aprobado, importe exacto, comprador y cuenta receptora, y luego introduce el importe y número de operación al generar el código. No hay cobro automático a precio personalizado. No reutilices un número de operación; el sistema comprueba duplicados. El ingreso especial se registra al canjear el código, no al generarlo; conserva el comprobante y atiende manualmente los pagos no canjeados. El usuario no debe pagar de nuevo al canjear. El código no sustituye una verificación externa de correo; compártelo únicamente con el destinatario.

## Instalación desde 0.99.8 en Codespaces

```sh
unzip -o Kundari-actualizacion-0999.zip
git apply --check actualizar-0999.patch && git apply actualizar-0999.patch
node -p "require('./package.json').version"
npm test
npm run check
git add -u && git add CAMBIOS-v0.99.8.md CAMBIOS-v0.99.9.md public/message-style998.js tests/refinement998.test.mjs tests/refinement998_isolated.py tests/refinement999_isolated.py
git commit -m "Kundari v0.99.9"
git push origin main
```

No requiere cambiar Supabase ni las variables existentes del piloto de Mercado Pago. Comprueba /healthz y /api/pilot575/status en Render. La beta privada sigue protegida. Antes de invitar compañeros, prueba una cuenta normal nueva sin vigencia, una prueba voluntaria, un código gratuito, tu cuenta de fundadora y una respuesta real de IA. Mantén copia de seguridad; no borres datos del navegador.

## Alcance y límites

783 pruebas Node correctas, comprobación sintáctica npm run check y prueba Chromium aislada con datos simulados de perfil gratuito, apodo, recuadro Premium y formulario privado. La IA real sigue sujeta a los límites del piloto (5 consultas por cuenta y 20 globales al día); no se asignan Soles comerciales reales. El acceso Premium controlado por el servidor corresponde a Kairumi en la nube; las herramientas locales siguen disponibles. No se verificaron cobros ni envío real de correos, Safari, migración de datos reales, ni confirmación automática de Mercado Pago. No se ha publicado ni modificado Render. No es un lanzamiento público certificado.
