import {createFx910} from './fx910.mjs';
import {syncConfig559,syncServer559} from './sync559.mjs';
import {createImageApi558} from './image558.mjs';
import {autoModel556} from './activation556.mjs';
import {createSpeechApi} from './speech-server.mjs';
import {createKairumiApi} from './kairumi-server.mjs';
import {createAccountApi} from './account-server.mjs';
import {audioApi} from './audio-server.mjs';
import http from 'node:http';
import {static520} from './static520.mjs';
import {resolve,sep} from 'node:path';
import {fileURLToPath} from 'node:url';
import {homedir} from 'node:os';
const root=fileURLToPath(new URL('./public',import.meta.url));
const port=Number(process.env.PORT||4173),host=process.env.HOST||'127.0.0.1';
const dataDirectory=resolve(process.env.KUNDARI_DATA_DIR||resolve(homedir(),'.kundari-data'));
if(dataDirectory===root||dataDirectory.startsWith(root+sep))throw Error('Los datos de cuentas deben estar fuera de public.');
const imageApi558=createImageApi558({host,port});
const speechApi=createSpeechApi({host,port});
const kairumiApi=createKairumiApi({host,port,model:await autoModel556()});
let syncConfig;
if(process.argv.includes('--sync')){try{if(host!=='127.0.0.1')throw Error('El servidor principal debe permanecer en 127.0.0.1.');syncConfig=await syncConfig559();}catch(e){console.warn(e.message+' La Mac sigue disponible; no se abrió una conexión insegura.');}}
const accountApi=createAccountApi({host,port,directory:dataDirectory,persistSessions:true,collaboration9941:process.env.KUNDARI_COLLAB_PILOT==='1',...(syncConfig?{publicOrigin:syncConfig.origin}:{})});
if(syncConfig){const secure=syncServer559(syncConfig,accountApi,root);secure.on('error',e=>console.warn('No se pudo abrir HTTPS:',e.message));secure.listen(syncConfig.port,syncConfig.ip,()=>console.log(`Kundari sincronización HTTPS: ${syncConfig.origin}/\nUsa un certificado de confianza en cada dispositivo. IA remota no habilitada.`));}
const fx910=createFx910();
http.createServer(async(req,res)=>{try{if(await fx910(req,res,new URL(req.url,'http://localhost').pathname))return;if(await imageApi558(req,res,new URL(req.url,'http://localhost').pathname))return;if(await speechApi(req,res,new URL(req.url,'http://localhost').pathname))return;if(await kairumiApi(req,res,new URL(req.url,'http://localhost').pathname))return;if(await accountApi(req,res,new URL(req.url,'http://localhost').pathname))return;if(await audioApi(req,res,new URL(req.url,'http://localhost').pathname,{host}))return;await static520(req,res,root);}catch{res.writeHead(404);res.end('No encontrado');}}).listen(port,host,()=>console.log(`Kundari: http://${host}:${port}\nDatos privados: ${dataDirectory}\nPerfil de fundadora: ${process.env.KUNDARI_FOUNDER_EMAIL&&process.env.KUNDARI_FOUNDER_SECRET?.length>=32?'configurado en esta Terminal':'no configurado en esta Terminal'}`));

// Explicit LAN preview only: never expose local account, admin or AI APIs over plain HTTP.
if(process.argv.includes('--cel')){
 const {lanAddress552}=await import('./lan552.mjs');
 const ip=lanAddress552(undefined,process.env.KUNDARI_LAN_IP||'');
 if(host!=='127.0.0.1'||!ip){console.warn('Vista móvil no disponible: conecta tu Mac a una red Wi-Fi privada. El servidor local conserva su configuración.');}
 else {
 const mobile=http.createServer(async(req,res)=>{const path=new URL(req.url,'http://localhost').pathname;if(path.startsWith('/api/')||path==='/api'){res.writeHead(403,{'Content-Type':'application/json','Cache-Control':'no-store'});return res.end(JSON.stringify({error:'Vista móvil local: usa Continuar sin cuenta. Las API y el motor de IA solo están disponibles en la Mac.'}));}if(req.headers.host!==`${ip}:${port}`){res.writeHead(403);return res.end();}await static520(req,res,root);});
 mobile.on('error',err=>console.warn('No se pudo abrir la vista móvil:',err.message));
 mobile.listen(port,ip,()=>console.log(`Kundari para celular: http://${ip}:${port}/\nVista local, misma Wi-Fi. Sin cuenta, sincronización ni IA remota. No publiques este puerto en Internet.`));
 }
}
