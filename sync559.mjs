// Explicit HTTPS pilot on the local network. No insecure fallback or public binding.
import {createServer} from 'node:https';
import {readFile} from 'node:fs/promises';
import {X509Certificate,createPrivateKey} from 'node:crypto';
import {lanAddress552} from './lan552.mjs';
import {static520} from './static520.mjs';
export function syncPath559(path,method){
 if(path==='/api/account/gallery64')return ['GET','POST'].includes(method);
 if(/^\/api\/account\/(status|privacy|snapshot\/meta|snapshot\/history(?:\/[a-f0-9]{64})?)$/.test(path))return method==='GET';
 if(/^\/api\/account\/(register|login|logout|password|sessions\/revoke-others)$/.test(path))return method==='POST';
 return path==='/api/account/snapshot'&&['GET','PUT','DELETE'].includes(method);
}
export async function syncConfig559(env=process.env,interfaces){
 const ip=lanAddress552(interfaces,env.KUNDARI_LAN_IP||''),port=Number(env.KUNDARI_SYNC_PORT||4443);
 if(!ip||!Number.isInteger(port)||port<1024||port>65535||port===Number(env.PORT||4173))throw Error('Sincronización: IP privada o puerto HTTPS inválido.');
 if(!env.KUNDARI_SYNC_CERT||!env.KUNDARI_SYNC_KEY)throw Error('Sincronización: configura KUNDARI_SYNC_CERT y KUNDARI_SYNC_KEY con un certificado HTTPS de confianza para la IP de tu Mac.');
 const [cert,key]=await Promise.all([readFile(env.KUNDARI_SYNC_CERT),readFile(env.KUNDARI_SYNC_KEY)]),leaf=new X509Certificate(cert);
 if(!leaf.checkIP(ip)||!leaf.checkPrivateKey(createPrivateKey(key))||Date.now()<Date.parse(leaf.validFrom)||Date.now()>Date.parse(leaf.validTo))throw Error('El certificado HTTPS no corresponde a la IP, clave o fecha actual.');
 const origin=`https://${ip}:${port}`;
 if(env.KUNDARI_PUBLIC_ORIGIN&&env.KUNDARI_PUBLIC_ORIGIN!==origin)throw Error('El origen público existente no coincide con el piloto de sincronización.');
 return {ip,port,origin,cert,key};
}
export function syncHandler559({origin,accountApi,root}){
 const host=new URL(origin).host;
 return async(req,res)=>{try{
  const path=new URL(req.url,origin).pathname;
  if(req.headers.host!==host||!req.socket.encrypted){res.writeHead(403,{'Cache-Control':'no-store'});return res.end();}
  if(path==='/api'||path.startsWith('/api/')){
   if(syncPath559(path,req.method)&&await accountApi(req,res,path))return;
   res.writeHead(403,{'Content-Type':'application/json','Cache-Control':'no-store'});return res.end(JSON.stringify({error:'El acceso HTTPS piloto solo permite cuenta y sincronización. La IA permanece en la Mac.'}));
  }
  await static520(req,res,root);
 }catch{if(!res.headersSent){res.writeHead(500);res.end('No se pudo completar la solicitud.');}else res.destroy();}};
}
export function syncServer559(config,accountApi,root){return createServer({key:config.key,cert:config.cert,minVersion:'TLSv1.2'},syncHandler559({...config,accountApi,root}));}
