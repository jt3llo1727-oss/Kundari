# Kundari v0.2.7 — Pruebas y límites

- `npm test`: 40 aprobadas, 0 fallos. Validan ciclos, fase, dimensiones y coordenadas de los atlas, integración y caché, además de las pruebas previas.
- `npm run check`: sintaxis correcta.
- Servidor local: HTTP 200 para el atlas del camaleón y módulo; bytes comparados con los originales.
- GIF de vista previa elaborado con los mismos doce fotogramas del atlas.
- No se ejecutó una prueba de interacción en Safari ni una prueba visual completa de la aplicación en navegador en esta entrega.
- Camaleón: marcha lenta ilustrada de perfil, sincronizada con desplazamiento; transparencia, patas alineadas al suelo, cambio de dirección. Es una secuencia generada, no captura de movimiento. La pausa mantiene pose de pie; escalada usa el ciclo rotado, no poses de agarre; no hay salto espontáneo en esta especie para evitar un comportamiento poco natural. Ojos independientes, cambio de color y sueño específico siguen pendientes. El modelo SVG anterior queda como respaldo de carga.
- Se conservan el hurón semirrealista, Cerbero articulado, retratos, almacenamiento local y puerto predeterminado. Exportar copia de seguridad y mantener el mismo navegador/origen al actualizar.
