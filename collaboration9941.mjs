import {randomUUID,randomBytes,createHash} from 'node:crypto';
import {join} from 'node:path';
import {levels9939,tier9939} from './public/benefits9939.js';
const fail=(status,message)=>Object.assign(Error(message),{status});
const digest=s=>createHash('sha256').update(s).digest('hex');
const text=(v,max,required=false)=>{if(typeof v!=='string'||v.length>max||(required&&!v.trim()))throw fail(400,'Revisa el tamaño y contenido de los campos.');return v;};
const safeId=v=>typeof v==='string'&&/^[a-f0-9-]{36}$/.test(v);
const now=()=>new Date().toISOString();
// Separate text-only shared documents. No access to private snapshots or attachments.
// Serialized persistence for the existing single-instance pilot only.
export function createCollaboration9941({root,readJSON,atomic,serial,body,send}){
 const file=join(root,'collab9941.json');
 const load=async()=>await readJSON(file)||{docs:[]};
 const role=(d,id)=>d.owner===id?'owner':d.members.find(m=>m.account===id)?.role;
 const brief=(d,id)=>({id:d.id,title:d.title,role:role(d,id),revision:d.revision,updated:d.updated});
 const view=(d,id)=>({...brief(d,id),content:d.content,comments:d.comments.map(c=>({id:c.id,text:c.text,created:c.created,author:c.author===id?'Tú':c.author===d.owner?'Propietario':'Colaborador'})),...(d.owner===id?{members:d.members.map(m=>({id:m.id,role:m.role,label:m.label})),invitations:d.invites.filter(i=>i.expires>Date.now()).map(i=>({id:i.id,role:i.role,expires:i.expires}))}:{})});
 return async(req,res,path,account,access)=>{
  if(!path.startsWith('/api/account/collab9941/'))return false;
  const action=path.split('/').at(-1),id=account.id;
  if(req.method==='GET'&&action==='list'){const db=await load();send(res,200,{documents:db.docs.filter(d=>role(d,id)).map(d=>brief(d,id)),limit:levels9939[tier9939(access)].spaces});return true;}
  if(req.method!=='POST')throw fail(405,'Método no permitido.');
  const input=await body(req,131072);
  if(!input||typeof input!=='object'||Array.isArray(input))throw fail(400,'Solicitud inválida.');
  await serial('collab9941',async()=>{
   const db=await load();const save=()=>atomic(file,db);
   if(action==='create'){
    if(db.docs.filter(d=>d.owner===id).length>=levels9939[tier9939(access)].spaces||db.docs.length>=100)throw fail(409,'Límite de espacios compartidos. Tus documentos existentes siguen disponibles.');
    if(input.consent!==true)throw fail(400,'Confirma que tienes permiso para compartir el texto.');const title=text(input.title,120,true).trim(),content=text(input.content,24000);
    const d={id:randomUUID(),owner:id,title,content,revision:1,updated:now(),members:[],invites:[],comments:[]};db.docs.push(d);await save();send(res,200,{document:view(d,id)});return;
   }
   if(action==='join'){
    if(typeof input.code!=='string'||! /^[a-f0-9]{48}$/.test(input.code))throw fail(400,'Código no válido.');
    const hash=digest(input.code);const d=db.docs.find(x=>x.invites.some(i=>i.hash===hash&&i.expires>Date.now()));
    if(!d)throw fail(404,'Invitación vencida o no disponible.');
    const invite=d.invites.find(i=>i.hash===hash);if(role(d,id))throw fail(409,'Ya tienes acceso.');if(d.members.length>=15)throw fail(409,'Límite de colaboradores del piloto.');
    d.members.push({id:randomUUID(),account:id,role:invite.role,label:'Colaborador '+(d.members.length+1)});d.invites=d.invites.filter(i=>i.id!==invite.id);await save();send(res,200,{document:view(d,id)});return;
   }
   const d=safeId(input.id)&&db.docs.find(x=>x.id===input.id);const r=d&&role(d,id);if(!r)throw fail(404,'Documento no disponible.');
   if(action==='open'){send(res,200,{document:view(d,id)});return;}
   if(action==='edit'){
    if(!['owner','edit'].includes(r))throw fail(403,'Tu permiso es de lectura.');if(input.revision!==d.revision)throw fail(409,'Hay cambios de otro dispositivo. Copia tu borrador antes de volver a abrir.');
    d.content=text(input.content,24000);d.title=text(input.title,120,true).trim();d.revision++;d.updated=now();await save();send(res,200,{document:view(d,id)});return;
   }
   if(action==='comment'){if(d.comments.length>=30)throw fail(409,'Límite de comentarios del piloto.');d.comments.push({id:randomUUID(),author:id,text:text(input.text,1000,true).trim(),created:now()});await save();send(res,200,{document:view(d,id)});return;}
   if(action==='leave'){if(r==='owner')throw fail(400,'El propietario debe retirar el espacio.');d.members=d.members.filter(m=>m.account!==id);await save();send(res,200,{left:true});return;}
   if(r!=='owner')throw fail(403,'Solo el propietario puede administrar el acceso.');
   if(action==='invite'){
    if(!['read','edit'].includes(input.role))throw fail(400,'Elige lectura o edición.');d.invites=d.invites.filter(i=>i.expires>Date.now());if(d.invites.length>=10)throw fail(409,'Retira alguna invitación pendiente.');
    const code=randomBytes(24).toString('hex');d.invites.push({id:randomUUID(),hash:digest(code),role:input.role,expires:Date.now()+86400000});await save();send(res,200,{document:view(d,id),code});return;
   }
   if(action==='revoke'){const before=d.members.length+d.invites.length;d.members=d.members.filter(m=>m.id!==input.target);d.invites=d.invites.filter(i=>i.id!==input.target);if(before===d.members.length+d.invites.length)throw fail(404,'Acceso no disponible.');await save();send(res,200,{document:view(d,id)});return;}
   if(action==='remove'){if(input.confirm!==true||input.revision!==d.revision)throw fail(409,'Confirma el retiro de la revisión actual.');db.docs=db.docs.filter(x=>x.id!==d.id);await save();send(res,200,{removed:true});return;}
   throw fail(404,'Ruta no disponible.');
  });return true;
 };
}
