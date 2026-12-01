# Kundari 0.54.8 · Kairumi · Paquete 05: Aprendizaje inteligente

Base acumulativa 0.54.7. Se mantiene el puerto 4173, el editor aprobado, las mascotas y los cobros desactivados.

- Estudio → Crear práctica, también disponible en Flashcards y Preguntas. Selecciona un apunte, fragmento literal autorizado, formato, cantidad máxima (3/5/10/15), materia y dificultad (IA).
- Kairumi: flashcards, opción múltiple, preguntas abiertas y casos hipotéticos. Envío al endpoint local existente sin memoria, historial, adjuntos ni web. Exige cita literal presente en el fragmento y valida la estructura; no equivale a comprobar la exactitud de la respuesta generada.
- Modo sin IA: tarjetas y preguntas abiertas de completar fragmentos extraídos del apunte. No inventa contenido. La cantidad real depende del material.
- Vista previa y selección antes de guardar. Se comprueba que el apunte no haya cambiado y se omiten duplicados por materia y pregunta. Se vincula el apunte de origen. Las tarjetas se incorporan a la repetición espaciada y las preguntas al banco y simulador existentes; las respuestas abiertas y casos conservan la revisión manual.
- Conserva Apuntes vivos, Estudia conmigo, progreso y recomendaciones locales existentes, sin crear otro chat. Las funciones nuevas no realizan evaluación automática de respuestas abiertas ni predicción de dominio.

## Verificación
616 pruebas automáticas (5 nuevas), comprobación sintáctica y recorrido de Chromium aislado: creación local sin modelo, generación de opción múltiple con modelo simulado, revisión previa, guardado mediante callback simulado y acceso al banco nativo. No se comprobó Ollama real, persistencia real en disco desde ese recorrido ni dispositivos físicos.
