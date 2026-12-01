# KUNDARI · Guía de beta privada
**Versión 0.56.7 · Paquete 24**
Tu mente, tus reglas.

## 1. Primera prueba: fundadora
Antes de actualizar, exporta tus datos y conserva la versión anterior y sus respaldos. Cierra las demás pestañas. No borres los datos del navegador. Descomprime la versión nueva, detén el servidor anterior con Ctrl+C y ejecuta desde la carpeta nueva:

```sh
npm i
npm run start:ia:cel
```

Mac: http://127.0.0.1:4173/ . iPhone/iPad: abre la dirección privada que indique la Terminal, en la misma red Wi-Fi. La vista HTTP no permite cuentas ni IA. No introduzcas contraseñas allí. Si cambia la IP, cambia el enlace. Para pruebas de sincronización usa únicamente HTTPS de confianza según CAMBIOS-v0.55.9.md y las instrucciones de despliegue.

## 2. Revisión guiada
En Ajustes → Acerca de → Beta privada, selecciona el dispositivo y navegador, realiza las diez pruebas con material ficticio y marca Correcto, Con problema o No disponible. No disponible no equivale a aprobado. Agrega pasos para reproducir errores y descarga el JSON. El archivo no contiene automáticamente apuntes, contraseñas, IDs de cuenta ni historial. El comentario es texto libre: revisa y quita cualquier dato personal antes de compartirlo por un canal privado. El panel no envía los resultados automáticamente. Una revisión por versión y navegador; reiniciar borra solo ese registro.

## 3. Piloto de confianza (propuesto, no iniciado)
Primero prueba tú en Mac y iPhone; después, cuando el acceso privado esté realmente desplegado, selecciona un grupo pequeño (por ejemplo 3–5 personas). Usa credenciales de piloto únicas y cuentas ficticias, perfiles de navegador separados. No uses expedientes, trabajos personales, información académica identificable ni datos bancarios reales. El modo preview permite pruebas locales en el navegador; el modo account-pilot requiere autorización y HTTPS. El despliegue de v0.56.4 restringe las rutas de IA, administración y pagos. No expongas el servidor de desarrollo a Internet. Revoca o rota las credenciales de acceso cuando termine el piloto.

## 4. Registro de errores
Clasifica los informes manualmente: P0 = pérdida o exposición de datos, cobro indebido o acceso no autorizado (detener piloto); P1 = función principal bloqueada; P2 = defecto con alternativa; P3 = mejora visual o sugerencia. Registra versión, dispositivo, pasos, resultado esperado y observado. Evita adjuntar datos reales. Repite las pruebas afectadas tras cada corrección.

## 5. Condiciones para considerar el lanzamiento público
- [ ] Cerrar todos los P0 y P1; repetir pruebas de guardado, restauración y conflictos entre pestañas en dispositivos reales.
- [ ] Aislar datos locales por cuenta, recuperación de contraseña, verificación de correo, eliminación de cuenta y política de privacidad. Revisar seguridad con especialistas.
- [ ] Validar servidor contratado, dominio, DNS, TLS, respaldos y restauración en instancia aislada, límites de abuso y monitoreo. No hay despliegue público realizado.
- [ ] Conectar IA remota con autenticación y límites; validar costos, calidad, búsqueda, imágenes, voz y privacidad. Probar móvil real.
- [ ] Probar Stripe real en sandbox, webhooks/conciliación, devoluciones, impuestos, facturación y cumplimiento de tiendas; confirmar membresías y acceso. Cobros reales siguen desactivados.
- [ ] Revisar derechos, licencias y contenido de Comunidad; moderación, publicación y soporte. Revisar plantillas y Kiremi en pantallas reales.
- [ ] Publicar términos, privacidad y canal de soporte; validar accesibilidad, seguridad y requisitos de distribución.

Los 24 paquetes representan entregas de desarrollo, no una certificación de que Kundari esté lista para usuarios reales. Las pruebas automatizadas no sustituyen el piloto físico ni la auditoría de producción. No habilitar cobros reales ni invitar público hasta resolver los bloqueos.
