// Single-server promotional grants. No payment processing or commercial feature gating.
import {createHash,randomBytes,randomUUID,timingSafeEqual} from 'node:crypto';
import {join} from 'node:path';
import {planById,expiry} from './public/billing.js';
const fail=(status,message)=>Object.assign(Error(message),{status});
const hash=s=>createHash('sha256').update(s).digest('hex');
const emailOK=s=>typeof s==='string'&&s.length<=254&&/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(s);
const day=86400000;
export function createPromos({root,readJSON,atomic,serial,body,send,adminToken=''}){
 const file=join(root,'promotions-v1.json'),read=async()=>await readJSON(file)||{codes:[]};
 const attempts=new Map();
 const admin=req=>adminToken.length>=24&&typeof req.headers['x-kundari-admin']==='string'&&timingSafeEqual(Buffer.from(hash(adminToken)),Buffer.from(hash(req.headers['x-kundari-admin'])));
 const status=(c,t)=>c.redeemed?'Canjeado':c.revoked?'Cancelado':c.redeemUntil<=t?'Vencido':'Disponible';
 const summary=(c,t)=>({id:c.id,plan:c.plan,price:c.price,originalPrice:c.originalPrice,email:c.email,created:c.created,redeemUntil:c.redeemUntil,status:status(c,t),redeemed:c.redeemed?{at:c.redeemed.at,start:c.redeemed.start,end:c.redeemed.end}:null});
 const mine=(db,u,t)=>db.codes.filter(c=>c.redeemed?.user===u.id).map(c=>({...summary(c,t),active:c.redeemed.start<=t&&c.redeemed.end>t}));
 function rate(id,t){for(const [k,v] of attempts)if(v.until<=t)attempts.delete(k);const a=attempts.get(id)||{n:0,until:t+600000};if(a.n>=10)throw fail(429,'Demasiados intentos. Intenta en diez minutos.');a.n++;attempts.set(id,a);}
 return async(req,res,path,u)=>{
  if(!path.startsWith('/api/account/promo/'))return false;
  const route=path.slice('/api/account/promo/'.length);
  if(route==='mine'&&req.method==='GET'){send(res,200,{grants:mine(await read(),u,Date.now()),payments:'disabled'});return true;}
  if(route==='list'&&req.method==='GET'){if(!admin(req))throw fail(403,'Se requiere clave administrativa.');const t=Date.now();send(res,200,{codes:(await read()).codes.map(c=>summary(c,t)).reverse()});return true;}
  if(req.method!=='POST')throw fail(405,'Método no permitido.');
  if(!['create','revoke','redeem'].includes(route))throw fail(404,'Ruta no disponible.');
  if(route!=='redeem'&&!admin(req))throw fail(403,'Se requiere clave administrativa.');
  if(route==='redeem')rate(u.id,Date.now());
  const p=await body(req,4096);if(!p||typeof p!=='object'||Array.isArray(p))throw fail(400,'Datos inválidos.');
  await serial('promotions-v1',async()=>{const db=await read(),t=Date.now();let result;
   if(route==='create'){
    const email=typeof p.email==='string'?p.email.trim().toLowerCase():'',plan=planById(p.plan),price=p.price,days=p.redeemDays;
    if(!emailOK(email)||!plan||plan.id==='trial'||!Number.isSafeInteger(price)||price<0||price>=plan.price||!Number.isSafeInteger(days)||days<1||days>365)throw fail(400,'Correo válido, plan de pago, precio entero inferior al normal y plazo de 1 a 365 días.');
    if(price>0&&p.manualConfirmed!==true)throw fail(400,'Confirma que recibiste el importe fuera de Kundari antes de emitir el código.');
    if(db.codes.length>=10000)throw fail(429,'Límite de códigos del piloto.');
    const raw=randomBytes(18).toString('hex').toUpperCase(),code='KD-'+raw.match(/.{6}/g).join('-');
    const c={id:randomUUID(),digest:hash(raw),email,plan:plan.id,price,originalPrice:plan.price,created:t,redeemUntil:t+days*day,revoked:false,redeemed:null,createdBy:u.id};db.codes.push(c);result={code,record:summary(c,t)};
   }else if(route==='revoke'){
    const c=db.codes.find(x=>x.id===p.id);if(!c)throw fail(404,'Código no encontrado.');if(status(c,t)!=='Disponible')throw fail(409,'Solo se puede cancelar un código disponible.');c.revoked=true;result={record:summary(c,t)};
   }else{
    const raw=typeof p.code==='string'&&p.code.length<=100?p.code.trim().toUpperCase().replace(/^KD-/,'').replace(/-/g,''):'';
    const c=/^[A-F0-9]{36}$/.test(raw)?db.codes.find(x=>x.digest===hash(raw)):null;
    if(!c||c.email!==u.email||status(c,t)!=='Disponible')throw fail(409,'Código no disponible para esta cuenta. Revisa el correo, la vigencia o si ya se utilizó.');
    const start=Math.max(t,...db.codes.filter(x=>x.redeemed?.user===u.id).map(x=>x.redeemed.end)),end=expiry(planById(c.plan),start);
    c.redeemed={user:u.id,at:t,start,end};result={record:summary(c,t),grants:mine(db,u,t)};
   }
   await atomic(file,db);send(res,200,result);
  });return true;
 };
}
