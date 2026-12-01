# Validación v0.21
- npm run check: revisión de sintaxis de módulos JS.
- npm test: 195 pruebas; incluye 4 nuevas para preferencias, tiempos y silencio, marcha articulada y caché. Se actualizaron las aserciones de versión y cantidad de colecciones.
- tests/companion21_isolated.py: Chromium, DOM real con persistencia simulada; verifica selección, articulaciones cambiantes, color, accesorios, habitación, notita, modo oculto, preferencias guardadas y ancho móvil de 390 px. No verifica el temporizador real de 15–60 minutos ni el service worker ni IndexedDB real.
- Pendientes: Safari, iPad, Android, pruebas de uso prolongado, render 3D y accesorios articulados. No hay apps nativas ni notificaciones externas.
