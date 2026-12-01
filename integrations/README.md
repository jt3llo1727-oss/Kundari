# Paquete 11 · Conector local de Kairumi (piloto)

El servidor de Kundari ofrece un único motor Ollama compartido con las otras apps. El conector es **servidor a servidor**, solo en loopback. No se activa en la vista Wi-Fi ni se publican claves al navegador. No instala ni modifica Kaedari, Kynari o Kiyari.

## Configuración

Genera una clave diferente por aplicación con `node -e "console.log(require('node:crypto').randomBytes(32).toString('hex'))"`. Guarda las claves en variables de entorno privadas, nunca en código público o repositorios. En el proceso que arranca Kundari configura `KAIRUMI_KEY_KAEDARI`, `KAIRUMI_KEY_KYNARI` o `KAIRUMI_KEY_KIYARI` según corresponda (32–128 caracteres ASCII alfanuméricos, guion o guion bajo). Configura además `KAIRUMI_MODEL` y ejecuta Ollama con el modelo descargado. Claves repetidas o inválidas no activan integraciones.

En el servidor de la otra app, después de autenticar y autorizar al usuario, importa `createEcosystemClient` desde `kairumi-client.mjs`:

```js
const chat = createEcosystemClient({app:'kaedari',key:process.env.KAIRUMI_KEY_KAEDARI});
const response = await chat({messages:[{role:'user',content:'Diseña una actividad pedagógica de ejemplo.'}]});
```

Cada app conserva su propio historial y permisos. El endpoint no guarda conversación ni consulta el almacenamiento de Kundari. Solo admite mensajes, estilo y perfil de procesamiento; no envíes datos personales, clínicos o de terceros. Usa casos ficticios o datos desidentificados. Las claves identifican apps, no usuarios; cada servidor cliente debe hacer su propia autenticación y autorización. El motor comparte capacidad y límites de frecuencia con Kundari. El acceso externo, cuentas compartidas, integración real de las tres apps, sincronización y validación clínica quedan pendientes. No usar como sistema de decisiones clínicas ni publicar en Internet.
