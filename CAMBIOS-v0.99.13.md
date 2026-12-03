# Kundari 0.99.13 · Inicio adaptable y guía interactiva

Actualización incremental desde 0.99.12. Conserva la base de datos, el origen web, las membresías, los archivos gráficos y la organización existente.

## Mejoras
- **Inicio adaptable gratuito** en Ajustes → Accesibilidad cognitiva: Inicio original (predeterminado), simplificado (acciones esenciales y pendientes) y una tarea a la vez (siguiente pendiente y primer paso disponible). Volver al Inicio original conserva las preferencias de widgets y sus datos.
- **Accesibilidad cognitiva** agrupada en entorno visual, organización/concentración y lectura. Las herramientas de apoyo y pausas de hiperfoco existentes permanecen opcionales.
- **Guía interactiva:** se actualizan los textos y los pasos de ayuda, Agenda, IA y accesibilidad; los recuadros muestran el icono de la herramienta cuando el elemento tiene un icono disponible. Ayuda incluye su icono original. El recorrido conserva sus controles de progreso, omisión y pausa existentes. No se impone la guía a quien crea una cuenta.
- **Primer acceso:** México, español y MXN como valores iniciales. Se respeta la zona horaria detectada y cualquier preferencia regional guardada. Una cuenta autenticada que no ha completado la bienvenida entra directamente al Inicio sin repetir las pantallas obligatorias de bienvenida; conserva la personalización opcional y el acceso a la guía. No se omite la comprobación de sesión ni se cambia el servidor de autenticación.
- **Compañero de IA:** nombre personalizado compartido entre cabecera de conversación y bienvenida, también sin mascota. Kairumi sigue siendo el motor. El nombre del usuario y del compañero se configuran por separado.
- **Actualizaciones:** comprobación al recuperar foco o conexión y cada 30 segundos con la app visible; reintento de activación cuando el usuario vuelve a un estado seguro. Se espera al guardado local y se evita recargar durante edición, grabación, concentración, examen, chat abierto o guía interactiva. Si hay varias ventanas, se difiere la activación. No borra IndexedDB ni el almacenamiento de usuario. La transición desde versiones antiguas aún depende de su service worker y puede requerir cerrar pestañas y reabrir. No se garantiza una migración automática sin probar Safari real.

## Verificación
- `npm run check`: correcto.
- `npm test`: 803 de 804 pruebas correctas, con 5 nuevas. La única prueba fallida es la comparación de iconos con los recursos recuperados de la copia antigua de apoyo; esos recursos no se incluyen en el parche. Comprueba las pruebas en tu repositorio con los recursos originales.
- Pruebas de módulos y código en entorno local reconstruido. No se ha realizado una prueba visual completa en navegador, registro real, despliegue en Render ni actualización entre versiones de Safari/iPhone. No se han modificado pagos, límites de IA ni la configuración de Supabase.

## Instalación

```bash
unzip -o Kundari-actualizacion-09913.zip
git apply --check actualizar-09913.patch && git apply actualizar-09913.patch
npm run check && npm test
```

Revisar el resultado antes de publicar. Usar `git add -u` y agregar explícitamente los archivos nuevos `CAMBIOS-v0.99.13.md`, `public/refinement9913.js` y `tests/refinement9913.test.mjs`; no agregar los ZIP ni parches de distribución. Hacer commit y push a main, desplegar el commit en Render y verificar `/healthz`. Conservar las variables de entorno y Supabase.
