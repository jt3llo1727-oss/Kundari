# Kundari v0.60.0 — ampliación controlada de sincronización

Base: v0.59.0. No cambia el formato de los datos, la interfaz de Inicio, las cuentas, los permisos, la IA ni los pagos.

- Piloto Render: límite configurable de 1 a 8 MiB por solicitud JSON completa (incluidos archivos codificados en base64). Se mantiene 1 MiB de forma predeterminada para que una actualización de código no requiera cambiar Supabase inmediatamente.
- Migración SQL opcional, en el proyecto Supabase existente: permite hasta 32 MiB de representación JSONB por registro. El adaptador limita las escrituras a 3 veces el límite de solicitud (hasta 24 MiB de JSON compacto), incluyendo hasta dos revisiones anteriores sujetas al presupuesto. No elimina ni recrea tablas, cuentas o registros. No cambia las reglas de acceso.
- El cliente detecta el límite efectivo comunicado por el servidor, acepta pilotos de 1–8 MiB y conserva la sincronización automática solo cuando la copia y la base común permiten hacerlo. El límite aparece en la pantalla de cuenta. La comprobación de tamaño utiliza bytes UTF-8 del JSON completo, no caracteres ni el tamaño del archivo original; si no cabe, se conserva el espacio local y se indica la opción de exportar.
- Se mantienen los controles de revisión esperada, SHA-256, separación de cuentas, conflictos, restauración con respaldo y bloqueo de rutas ajenas al piloto. No se añade fusión automática de ediciones concurrentes.

## Activación (piloto privado existente)

1. Antes de cambiar nada, exporta un respaldo verificado de cada dispositivo relevante y realiza un respaldo privado de Supabase. Prueba la restauración en un entorno aislado. No subas respaldos o secretos a GitHub.
2. Aplica el parche 0.60.0. Si no necesitas ampliar todavía, deja `KUNDARI_SNAPSHOT_LIMIT_MIB` sin definir: conservará 1 MiB y el esquema original funcionará.
3. En el SQL Editor del proyecto Supabase que ya usa Render, ejecuta `deploy/supabase600.sql`. Comprueba que el límite antiguo de 4194304 bytes no siga presente con otro nombre. No vuelvas a ejecutar la creación inicial del piloto ni elimines la tabla. Mantén RLS y los permisos de servidor existentes.
4. En el servicio Render existente, añade la variable `KUNDARI_SNAPSHOT_LIMIT_MIB=8` (o un entero entre 1 y 8) y despliega el commit 0.60.0. No expongas `SUPABASE_SECRET_KEY` al cliente. No cambies el origen ni habilites IA/pagos.
5. Comprueba el estado de la cuenta y el límite indicado, con una cuenta de prueba: sincroniza una nota y un archivo de más de 1 MiB, restaura en un segundo dispositivo, comprueba el historial y un conflicto deliberado. Verifica que los archivos restaurados sean idénticos y los datos del dispositivo se mantengan ante un fallo de red. Solo entonces utiliza datos que te importe conservar; exporta respaldos periódicos independientes.

## Límites y reversión

Sigue siendo un piloto de una única instancia y diez cuentas, con copias completas y un registro JSONB por cuenta. 8 MiB de JSON no equivalen a 8 MiB de adjuntos: base64 aumenta el tamaño aproximadamente un tercio, además del contenido y metadatos. No se garantiza capacidad para bibliotecas grandes, carga incremental, almacenamiento de objetos, alta concurrencia ni sincronización de chats. Las lecturas del piloto aún descargan registros completos con su historial. Debe verificarse latencia, memoria, límites y cuotas reales de Render/Supabase antes de ampliar a estudiantes. No reduzcas el límite o reviertas al esquema anterior tras guardar copias grandes sin exportar y verificar primero; las revisiones podrían dejar de caber en el presupuesto anterior. La ampliación SQL no necesita revertirse para usar el límite anterior. Las pruebas automatizadas usan almacenamiento Supabase simulado, no servicios reales.
