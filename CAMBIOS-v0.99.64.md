# Kundari 0.99.64 — Biblioteca y Estudio creativo

Actualización acumulativa de 0.99.63 R2. No requiere borrar datos ni reiniciar el perfil.

- Encabezado compartido con Inicio, también en carpetas y cuadernos.
- Biblioteca: categorías globales, colección por defecto, controles compactos, paneles de herramientas y personalización, seis vistas, orden y tamaño por barra.
- Primera carpeta > primer cuaderno > apunte de bienvenida; la migración se realiza una sola vez y conserva el contenido original. No recrea elementos eliminados voluntariamente.
- Cuaderno Organizador (contenido propio) y Escritura (edición paginada existente), elección al crear/personalizar. Los documentos pueden seguir independientes. El editor de escritura avanzada se aborda posteriormente.
- Estudio creativo por carpeta, cuaderno y apunte, con vista previa, diseños propios, galería oficial y comunitaria, favoritos, importación y exportación JSON de apariencia.
- La galería publica solo los ajustes visuales admitidos, con título público y confirmación. No publica texto de notas, archivos, imágenes privadas ni datos de identidad. La comunidad requiere cuenta y almacenamiento de servidor; permite retirar diseños propios.
- Se conservan las plantillas y las colecciones existentes, y Añadir contenido. Su reducción/rediseño queda para otra versión.
- No se modificó Render ni se ejecutó migración remota.

## Instalación
Descomprime en una copia de prueba de Kundari. Desde la raíz:
```sh
npm install
npm test
npm run check
PORT=4199 npm start
```
En Codespaces abre el puerto 4199. Antes de producción, si se usa Supabase, aplicar `deploy/supabase9964.sql` desde SQL Editor para habilitar la clave de galería. Es una ampliación de la restricción de claves; no cambia filas existentes. Mantener las variables de Render actuales.
Verifica visualmente en Mac, iPad e iPhone y en temas claro y oscuro antes del despliegue. No se ha ejecutado una prueba visual con navegador real en esta entrega.
