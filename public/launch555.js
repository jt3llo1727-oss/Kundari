import {readerAvailability570} from './reader570.js';
// Package 12: read-only diagnostics. Never send documents, credentials or messages.
export const release555='0.99.51';
export async function launchChecks555(request=globalThis.fetch){
 const get=async path=>{try{const r=await request(path,{cache:'no-store',signal:AbortSignal.timeout(7000)});return {status:r.status,data:r.ok?await r.json():null};}catch{return {status:0,data:null};}};
 const reader=readerAvailability570(request);
 const [version,status,health,audio]=await Promise.all(['/release.json','/api/kairumi/status','/api/kairumi/health','/api/audio/status'].map(get));
 const row=(id,title,state,detail)=>({id,title,state,detail});const blocked=status.status===403;const configured=status.data?.configured===true;const installed=configured&&health.data?.reachable===true&&health.data?.installed===true;
 return [
 row('release','Versión del servidor',version.data?.version===release555?'ready':'pending',version.data?.version===release555?`Kundari ${release555}`:version.data?.version?'Versión distinta de la interfaz: comprueba la actualización.':'No se pudo comprobar la versión.'),
 row('engine','Motor de conversación',installed?'ready':'pending',status.data?.cloud?'Piloto de texto en nube configurado; comprueba una respuesta real.':blocked?'Acceso móvil de prueba: IA no disponible.':installed?'Modelo instalado y motor accesible. Falta validar una respuesta real.':!configured?'Instala Ollama y ejecuta npm run start:ia:cel en la Mac.':health.data?.reachable?'El modelo configurado no está instalado.':'Ollama no responde.'),
 row('vision','Análisis de imágenes',installed&&status.data?.visionConfigured===true&&health.data?.visionInstalled===true?'ready':'pending',installed&&status.data?.visionConfigured===true&&health.data?.visionInstalled===true?'Modelo visual instalado; falta validar imágenes reales.':blocked?'Disponible solo en la Mac por ahora.':'Requiere modelo visual instalado y configurado.'),
 row('web','Investigación en Internet','pending',status.data?.webConfigured===true?'Proveedor configurado; falta validar una consulta real.':blocked?'Disponible solo en la Mac por ahora.':'Brave Search aún no está configurado.'),
 row('audio','Transcripción de audio','pending',audio.data?.enabled===true?'Whisper configurado; falta validar una transcripción real.':blocked?'Disponible solo en la Mac por ahora.':'Whisper aún no está configurado.'),
 row('mobile','Acceso móvil y sincronización','pending','Vista HTTP sin API privadas. Existe un piloto HTTPS de sincronización manual; requiere certificado de confianza y cuenta. IA móvil pendiente.'),
 row('payments','Membresías y pagos','pending','Cobros reales desactivados por decisión del proyecto.'),
 row('production','Publicación','pending','Faltan pruebas con servicios reales, seguridad, privacidad y distribución. No es una versión de producción.'),
 await reader];
}
export function mountLaunch555(root,request){
 if(!root)return;const list=root.querySelector('[data-launch-results]'),button=root.querySelector('[data-launch-refresh]');let epoch=0;
 const run=async()=>{const current=++epoch;button.disabled=true;list.replaceChildren();const msg=document.createElement('p');msg.textContent='Comprobando servicios…';msg.setAttribute('role','status');list.append(msg);const rows=await launchChecks555(request);if(current!==epoch||!root.isConnected)return;list.replaceChildren();for(const r of rows){const item=document.createElement('article');item.className='k555-check';const title=document.createElement('strong');title.textContent=r.title;const detail=document.createElement('p');detail.textContent=r.detail;const label=document.createElement('small');label.className='k555-state '+r.state;label.textContent=r.state==='ready'?'Disponible para probar':'Pendiente';item.append(title,label,detail);list.append(item);}button.disabled=false;};button.addEventListener('click',run);run();
}
