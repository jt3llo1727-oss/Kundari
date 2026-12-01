# Subject Studio · v0.28.12
Base: v0.28.11 Widget Studio. Sin cambios en el servidor, storage.js ni editor.

- `npm run check`: aprobado.
- `npm test`: 255 pruebas aprobadas; se actualizaron las dos expectativas de la fábrica de perfiles para que inicie vacía y se añadieron cuatro pruebas de Subject Studio.
- Chromium: carga sin materias, omitir bienvenida, orden de Inicio, creación de materia, descripción, paleta Lavanda, tamaño largo, emoji, carga de logo, vista previa, desaparición de la bienvenida, comprobación de los datos guardados, apertura de materia, creación de cuaderno y acceso al editor. Sin errores JavaScript en ese recorrido.
- La prueba de navegador ejecutó los módulos de la aplicación con almacenamiento simulado y assets locales parcialmente disponibles; la navegación directa fue bloqueada por la política del navegador de pruebas. No es una prueba de IndexedDB real ni de Safari; las capturas pueden no incluir todos los recursos gráficos.
- Los datos existentes no se migran ni se eliminan. Se conserva incluso una materia Introducción de versiones anteriores; los nuevos perfiles no la reciben. Al guardar la personalización de una materia se aplica el nuevo estilo de tarjeta; su ID y los apuntes vinculados permanecen.
- La altura definida en el diálogo sirve como valor predeterminado; los ajustes individuales de cada espacio mantienen sus propias preferencias. Los estilos de tarjeta se aplican a la materia, no a la paleta global ni a las hojas del editor. Las fotos y logos se reducen y guardan localmente. El logo propio tiene prioridad sobre emoji e icono; solo se admiten PNG, JPEG y WebP. La creación de materias mediante IA no está implementada en esta versión.
- Antes de actualizar: exportar un respaldo de Kundari, detener servidor anterior, abrir la carpeta actualizada y usar el mismo puerto 4173 y perfil de navegador. No borrar datos del sitio.
