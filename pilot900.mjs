import {randomUUID, timingSafeEqual, createHash} from 'node:crypto';
import {join} from 'node:path';
import {plans} from './public/billing.js';
const fail=(status,message)=>Object.assign(new Error(message),{status});
// Public avatars are small raster images only; no remote URLs or SVG.
export function avatar920(value){
 if(value==='')return '';
 if(typeof value!=='string'||value.length>22000||!/^data:image\/jpeg;base64,[A-Za-z0-9+/]+={0,2}$/.test(value))throw fail(400,'Foto JPEG no válida o demasiado grande.');
 const raw=value.slice(23),b=Buffer.from(raw,'base64');
 if(b.toString('base64')!==raw||b.length<20||b.length>16000||b[0]!==255||b[1]!==216||b.at(-2)!==255||b.at(-1)!==217)throw fail(400,'Foto JPEG no válida.');
 // Restrict frame dimensions, reject metadata segments (browser re-encodes).
 let i=2,frame=false;
 while(i+4<b.length){if(b[i++]!==255)break;const marker=b[i++];if(marker===218){if(frame)return value;break;}const n=b.readUInt16BE(i);if(n<2||i+n>b.length)break;if(marker>=225&&marker<=239||marker===254)break;if([192,193,194].includes(marker)){if(n<8)break;const h=b.readUInt16BE(i+3),w=b.readUInt16BE(i+5);if(!w||!h||w>160||h>160)break;frame=true;}i+=n;}
 throw fail(400,'Foto JPEG no válida.');
}
export function sections920(value){if(!Array.isArray(value)||value.length<1||value.length>8||value.some(x=>typeof x!=='string'||!x.trim()||x.trim().length>100))throw fail(400,'Usa de 1 a 8 secciones de hasta 100 caracteres.');return value.map(x=>x.trim());}
const sha=s=>createHash('sha256').update(s).digest();
export function createPilot900({root,readJSON,atomic,serial,body,send,founderEligible,founderSecret}){
 const file=join(root,'pilot900.json');
 const empty=()=>({profiles:{},follows:{},orders:[],posts:[]});
 const load=async()=>{const d=await readJSON(file)||empty();d.posts??=[];d.notices??=[];return d;};
 const auth=(a,input)=>{if(!founderEligible(a)||typeof input?.secret!=='string'||input.secret.length>512||!timingSafeEqual(sha(input.secret),sha(founderSecret)))throw fail(403,'Administración no autorizada.');};
 const view=(d,id)=>Object.entries(d.profiles).map(([key,p])=>({id:p.publicId,alias:p.alias,bio:p.bio,avatar:p.avatar||'',followers:Object.values(d.follows).filter(a=>a.includes(key)).length,following:(d.follows[key]||[]).filter(x=>d.profiles[x]).length,followed:(d.follows[id]||[]).includes(key),mine:key===id,posts:d.posts.filter(x=>x.owner===key).map(({owner,...post})=>post)}));
 const notify=(d,to,from,type,postId=null)=>{if(to===from)return;d.notices=d.notices.filter(n=>!(n.to===to&&n.from===from&&n.type===type&&n.postId===postId));d.notices.push({id:randomUUID(),to,from,type,postId,created:new Date().toISOString(),read:false});d.notices=d.notices.slice(-1000);};
 const notices=(d,id)=>d.notices.filter(n=>n.to===id&&d.profiles[n.from]&&(!n.postId||d.posts.some(p=>p.id===n.postId))).slice(-50).reverse().map(n=>({id:n.id,alias:d.profiles[n.from].alias,profileId:d.profiles[n.from].publicId,type:n.type,created:n.created,read:n.read, title:n.postId?d.posts.find(p=>p.id===n.postId)?.title:undefined}));
 return async(req,res,path,a)=>{
  if(!path.startsWith('/api/account/pilot900/'))return false;
  const action=path.split('/').at(-1),id=a.id;
  if(req.method==='GET'&&action==='community'){const d=await load();send(res,200,{profiles:view(d,id)});return true;}
  if(req.method==='GET'&&action==='feed'){const d=await load();const followed=d.follows[id]||[];send(res,200,{posts:d.posts.filter(x=>followed.includes(x.owner)&&d.profiles[x.owner]).slice(-100).reverse().map(({owner,...p})=>({...p,alias:d.profiles[owner].alias,profileId:d.profiles[owner].publicId}))});return true;}
  if(req.method==='GET'&&action==='notices'){const d=await load();send(res,200,{notices:notices(d,id)});return true;}
  if(req.method==='GET'&&action==='orders'){const d=await load();send(res,200,{orders:d.orders.filter(o=>o.owner===id).map(({owner,...o})=>o),mode:'simulation'});return true;}
  if(req.method!=='POST')throw fail(405,'Método no permitido.');
  const input=await body(req,action==='profile'?28000:4096);
  await serial('pilot900',async()=>{const d=await load();
   if(action==='profile'){if(input?.visible===false){delete d.profiles[id];delete d.follows[id];d.notices=d.notices.filter(n=>n.to!==id&&n.from!==id);d.posts=d.posts.filter(x=>x.owner!==id);for(const k of Object.keys(d.follows))d.follows[k]=d.follows[k].filter(x=>x!==id);}else{const alias=typeof input?.alias==='string'?input.alias.trim():'';const bio=typeof input?.bio==='string'?input.bio.trim():'';if(/^(kundari(?:[._ -](?:ceo|admin|founder|support|soporte|official|oficial))?|kairumi|kiremi)$/i.test(alias))throw fail(400,'Alias reservado.');if(alias.length<3||alias.length>32||bio.length>300||!/^[\p{L}\p{N}_. -]+$/u.test(alias))throw fail(400,'Alias de 3 a 32 caracteres y biografía de hasta 300.');if(Object.entries(d.profiles).some(([k,p])=>k!==id&&p.alias.toLowerCase()===alias.toLowerCase()))throw fail(409,'Alias público en uso.');if(Object.keys(d.profiles).length>=100&&!d.profiles[id])throw fail(409,'Límite del piloto.');const avatar=input.avatar===undefined?(d.profiles[id]?.avatar||''):avatar920(input.avatar);d.profiles[id]={alias,bio,avatar,publicId:d.profiles[id]?.publicId||randomUUID()};}await atomic(file,d);send(res,200,{profiles:view(d,id)});return;}
   if(action==='follow'){const target=Object.keys(d.profiles).find(k=>d.profiles[k].publicId===input?.target);if(!d.profiles[id]||!target||target===id||typeof input.follow!=='boolean')throw fail(400,'Perfil no disponible. Publica tu perfil primero.');const set=new Set(d.follows[id]||[]);if(input.follow&&!set.has(target)){set.add(target);notify(d,target,id,'follow');}else if(!input.follow){set.delete(target);d.notices=d.notices.filter(n=>!(n.from===id&&n.to===target&&n.type==='follow'));}d.follows[id]=[...set];await atomic(file,d);send(res,200,{profiles:view(d,id)});return;}
   if(action==='publish'){if(!d.profiles[id])throw fail(403,'Publica tu perfil primero.');const title=typeof input?.title==='string'?input.title.trim():'',description=typeof input?.description==='string'?input.description.trim():'';if(!title||title.length>100||!description||description.length>500)throw fail(400,'Título y descripción requeridos (100 y 500 caracteres).');if(d.posts.filter(x=>x.owner===id).length>=10||d.posts.length>=500)throw fail(409,'Límite de publicaciones del piloto.');const kind=input.kind==='template'?'template':'text';const sections=kind==='template'?sections920(input.sections):undefined;if(kind==='template'&&input.permission!==true)throw fail(400,'Confirma que tienes permiso para compartir la plantilla.');const post={id:randomUUID(),owner:id,title,description,kind,...(sections?{sections,license:'Uso personal gratuito'}:{}),created:new Date().toISOString()};d.posts.push(post);for(const [to,targets] of Object.entries(d.follows))if(d.profiles[to]&&targets.includes(id))notify(d,to,id,'post',post.id);await atomic(file,d);send(res,200,{profiles:view(d,id)});return;}
   if(action==='unpublish'){const post=d.posts.find(x=>x.id===input?.id&&x.owner===id);if(!post)throw fail(404,'Publicación no disponible.');d.posts=d.posts.filter(x=>x.id!==post.id);d.notices=d.notices.filter(n=>n.postId!==post.id);await atomic(file,d);send(res,200,{profiles:view(d,id)});return;}
   if(action==='read-notices'){for(const n of d.notices)if(n.to===id)n.read=true;await atomic(file,d);send(res,200,{notices:notices(d,id)});return;}
   if(action==='order'){const plan=plans.find(p=>p.id===input?.plan&&p.price>0);if(!plan)throw fail(400,'Plan no válido.');if(d.orders.length>=1000||d.orders.filter(o=>o.owner===id&&o.status==='pending').length>=5)throw fail(409,'Límite de pedidos de prueba.');const o={id:randomUUID(),owner:id,plan:plan.id,cents:plan.price*100,currency:'MXN',status:'pending',created:new Date().toISOString(),test:true};d.orders.push(o);await atomic(file,d);const {owner,...safe}=o;send(res,200,{order:safe});return;}
   if(action==='admin'||action==='review'){auth(a,input);if(action==='review'){const o=d.orders.find(o=>o.id===input.id);if(!o||o.status!=='pending'||!['approved-test','rejected'].includes(input.status))throw fail(409,'Pedido no disponible para revisión.');o.status=input.status;o.reviewed=new Date().toISOString();await atomic(file,d);}send(res,200,{orders:d.orders.map(({owner,...o})=>o),realIncomeCents:0,mode:'simulation'});return;}
   throw fail(404,'Ruta no disponible.');
  });return true;
 };
}
