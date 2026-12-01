# Kundari v0.57.7 · Corrección del editor y sincronización

Actualización acumulativa sobre v0.57.6. Mantiene el repositorio, el servicio Render, el puerto local y la base de datos existentes.

- Enter en el título enfoca un bloque de texto editable real; si la primera hoja no contiene texto editable, crea un párrafo inicial sin eliminar el contenido existente.
- Los controles Añadir hoja, Nueva página y Nueva subpágina mantienen sus iconos, funciones y textos en pantallas amplias. En móviles conservan los nombres accesibles y usan iconos compactos. La fila de inserción puede adaptarse a varias líneas sin superposiciones.
- El indicador de guardado abre Cuenta y sincronización. Si la copia remota es antigua y no verificable, se muestra un flujo explícito para crear una copia nueva desde el dispositivo completo: comparación de cantidades, descarga del respaldo local, doble confirmación y control de revisión. Un dispositivo con menos elementos no puede iniciar esta migración. La comprobación de cantidades no garantiza igualdad de contenidos; el usuario debe confirmar que conserva sus datos completos. No se certifica ni restaura automáticamente una copia antigua no verificada. Se mantiene la protección frente a revisiones en conflicto y el límite de almacenamiento del piloto.
- Se actualizan los indicadores de versión y la caché de recursos. No se requiere modificar Supabase, sus credenciales o Render.

## Verificación
- `npm test`: 721 pruebas aprobadas, 0 fallos.
- `npm run check`: comprobación de sintaxis.
- Chromium aislado: Enter del título al cuerpo y escritura sin clic adicional; 13 controles de inserción sin superposición en 1440, 1024, 768 y 390 px. Se ejecutaron los módulos y estilos reales de la app con almacenamiento simulado. La navegación HTTP local del entorno fue bloqueada; no se comprobó Safari real ni la sincronización contra Supabase de producción.

## Publicación
Subir el código al mismo repositorio y desplegar el último commit en el servicio Render existente. Después comprobar `/healthz` (0.57.7). No borrar almacenamiento local ni cambiar variables de entorno. Para activar una copia antigua, hacerlo solo desde la Mac que conserva los apuntes completos y seguir las confirmaciones de la interfaz. Si el iPhone ya contiene datos, revisar las copias antes de recuperar; no sobrescribir desde el iPhone vacío.
