# Kundari 0.28.15 · Papel, color e identidad
Base: 0.28.14 Notebook Studio Pauta. Mantiene el servidor local en 127.0.0.1:4173.

Cambios: posición superior/central/inferior y desplazamiento de pauta; papel y guías personalizables; nuevas pautas decorativas; selector de colores compartido, paleta editable y temas automáticos; adaptación de Inicio y, especialmente, acceso, registro y bienvenida al tema. El selector de apariencia de acceso preserva los campos al cambiar de tema. El sol vectorial conserva la geometría original y sigue el contraste.

Validación: npm run check; npm test (267/267); prueba Chromium aislada con almacenamiento simulado: registro en lavanda, acceso oscuro, conservación del identificador, bienvenida en lavanda, configuración y herencia de papel, selector y paleta guardada, Inicio. No equivale a prueba de Safari ni IndexedDB real.

Limitaciones: las pautas avanzadas son fondos visuales, no editores Cornell/música especializados; falta verificar texto de tamaños mixtos, tablas, imágenes y exportación. No se han implementado plantillas de papel importadas, cuentagotas, márgenes independientes, encabezados/pies, vista doble ni recuperación de contraseña en esta entrega. La apariencia previa al acceso se guarda en el perfil local, no se sincroniza por cuenta. Los apuntes locales aún no están aislados por cuenta.
