# Notebook Studio Refresh · 0.28.14

Revisión acumulativa de Notebook Studio. El personalizador tiene vista previa grande, pestañas Estilo/Diseño/Texto/Decoración/Mis diseños, muestras visuales y variantes Composition. Los cuadernos nuevos creados mediante Nuevo cuaderno empiezan con Composition borgoña. Se conservan los valores existentes; la textura Composition y su etiqueta clásica se modernizan en las portadas ya existentes de ese tipo. El diseño visual de referencia es conceptual; esta implementación utiliza el diálogo de Kundari y no altera la navegación general.

Ejecutar con `KAIRUMI_MODEL=qwen2.5:3b KAIRUMI_VISION_MODEL=moondream npm start` desde la carpeta del proyecto y abrir http://127.0.0.1:4173/. Respaldar los datos antes de actualizar.

Validación: 257 pruebas Node aprobadas, npm run check aprobado, tests/notebook_studio_isolated.py aprobado en Chromium con almacenamiento simulado (vista previa Composition, pestañas, guardado, plantillas, marcadores, separadores, duplicación y navegación al editor). Safari e IndexedDB real pendientes. No se implementan vistas 3D del lomo ni páginas como en la imagen conceptual.
