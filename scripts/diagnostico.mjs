import {launchChecks555} from '../public/launch555.js';
const port=Number(process.env.PORT||4173);if(!Number.isInteger(port)||port<1||port>65535)throw Error('PORT no válido');
const rows=await launchChecks555((path,options)=>fetch(`http://127.0.0.1:${port}${path}`,options));
console.log('Kundari · diagnóstico local (sin enviar documentos ni iniciar cobros)');for(const row of rows)console.log(`${row.state==='ready'?'[Disponible para probar]':'[Pendiente]'} ${row.title}: ${row.detail}`);
if(rows[0].state!=='ready')process.exitCode=1;

