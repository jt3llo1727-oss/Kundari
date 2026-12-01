import {timingSafeEqual} from 'node:crypto';
export const ecosystemApps=Object.freeze(['kundari','kaedari','kynari','kiyari']);
const validKey=k=>typeof k==='string'&&/^[A-Za-z0-9_-]{32,128}$/.test(k);
export function ecosystemKeys(env=process.env){
 const pairs=ecosystemApps.map(app=>[app,env['KAIRUMI_KEY_'+app.toUpperCase()]]).filter(([,k])=>validKey(k));
 // Duplicate credentials disable every affected integration rather than sharing access.
 return new Map(pairs.filter(([,k])=>pairs.filter(([,other])=>other===k).length===1));
}
export function ecosystemIdentity(req,keys,port){
 if(!['127.0.0.1','::1','::ffff:127.0.0.1'].includes(req.socket?.remoteAddress)||!['127.0.0.1','localhost','[::1]'].some(h=>req.headers.host===`${h}:${port}`)||req.headers.origin||req.headers['sec-fetch-site'])return null;
 const auth=req.headers.authorization; if(typeof auth!=='string'||!auth.startsWith('Bearer '))return null;
 const token=auth.slice(7);if(!validKey(token))return null;
 for(const [app,key] of keys){const a=Buffer.from(token),b=Buffer.from(key);if(a.length===b.length&&timingSafeEqual(a,b))return app;}return null;
}
export function ecosystemInput(raw,app){
 if(!raw||typeof raw!=='object'||Array.isArray(raw)||!ecosystemApps.includes(app))throw Error('Solicitud inválida.');
 const allowed=new Set(['app','messages','tone','processingProfile']);
 if(Object.keys(raw).some(k=>!allowed.has(k)))throw Error('Este contrato solo acepta mensajes y preferencias de procesamiento; no admite recuerdos ni expedientes.');
 if(raw.app!==undefined&&raw.app!==app)throw Error('La aplicación no coincide con la credencial.');
 return {app,messages:raw.messages,tone:raw.tone,processingProfile:raw.processingProfile,temporary:false,memories:[],companion:false};
}
