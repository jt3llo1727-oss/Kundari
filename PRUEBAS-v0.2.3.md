# Pruebas · Kundari 0.2.3

- `npm run check`: correcto, sintaxis de los módulos y servidor.
- `npm test`: 21/21 pruebas aprobadas, incluidas las 18 anteriores y tres nuevas para el perfil Terry, preferencias desactivables y ausencia del control flotante.
- Servidor HTTP local: respuesta 200 en `/` (puerto de prueba 4183; puerto predeterminado sigue siendo 4173).
- Navegación automatizada: Chromium bloqueó localhost con `ERR_BLOCKED_BY_ADMINISTRATOR`. No se verificó visualmente la nueva interacción, el sonido o la animación en Safari. No se declara aprobación en iOS.
- Se conserva el esquema IndexedDB y el código del resto de módulos. Exportar respaldo antes de actualizar.

Prueba manual: abrir Ajustes, aplicar perfil Terry, verificar nombre y tamaño, navegar al Inicio, comprobar recorrido, salto y ascenso por bordes; tocar para saludo y tono; cambiar opciones y recargar, comprobar que siguen guardadas; verificar que los apuntes antiguos permanecen. Comprobar concentración y reducción de movimiento.
