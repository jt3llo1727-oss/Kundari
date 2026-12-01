# Verificación v0.11
- `npm run check`: correcto.
- `npm test`: 160/160. Siete nuevas pruebas de recuperación, compatibilidad de respaldo sin papelera, IDs duplicados, registros inválidos, archivos base64 faltantes/adicionales y cadena base64 grande. Se mantuvieron las pruebas previas, incluida la API HTTP de cuentas; se actualizó el número de caché esperado.
- `python tests/reliability_isolated.py`: correcto. Papelera, recuperar, eliminar definitivamente, diagnóstico y verificación no destructiva en Chromium con almacenamiento simulado.
- `python tests/study_isolated.py`, `ink_isolated.py`, `account_isolated.py`: correctos, en Chromium con almacenamiento simulado; cuenta con transporte simulado.
- No se verificó Safari, persistencia IndexedDB real, service worker en navegador real, ni despliegue remoto. Las pruebas aisladas no equivalen a una auditoría integral. No se han probado respaldos de usuarios reales. La compatibilidad con la v0.10 se conserva por esquema, origen y módulos; siempre exportar copia previa.
