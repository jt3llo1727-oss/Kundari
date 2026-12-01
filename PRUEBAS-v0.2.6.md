# Kundari v0.2.6 — Pruebas y límites

- npm test: 36 aprobadas, 0 fallos. Incluyen los 12 índices de fotogramas, coordenadas del atlas, ciclo, fase ligada a distancia, pausa y caché. Las pruebas matemáticas del SVG anterior siguen validando únicamente el respaldo vectorial, no la biomecánica de las nuevas ilustraciones.
- npm run check: módulos y servidor sin errores de sintaxis.
- Servidor local: HTTP 200 para el atlas PNG, bytes coinciden con el archivo original.
- Vista previa GIF generada a partir de los mismos 12 fotogramas del atlas, con fondo pergamino solo para la demostración.
- Prueba completa en Chromium bloqueada por ERR_BLOCKED_BY_ADMINISTRATOR al navegar a localhost. Pendiente verificar en Safari del usuario.
- Hurón: arte semirrealista de perfil, 12 poses de marcha generadas, transparencia y suelo alineado. No es captura de movimiento ni garantía de exactitud anatómica. Pausa en pose de pie; salto reutiliza poses; ascenso rota el ciclo. No hay poses semirrealistas específicas de sueño, salto o escalada. El SVG anterior queda como respaldo de carga.
- Cerbero y camaleón permanecen articulados como en v0.2.5. Sin cambios en los retratos del selector ni en el almacenamiento, puerto, notas o demás módulos.
- Exportar copia de seguridad antes de actualizar, conservar la carpeta anterior y usar el mismo navegador y origen.
