import {randomUUID} from 'node:crypto';
import {join} from 'node:path';
const fail=(status,message)=>Object.assign(new Error(message),{status});
const clean=(v,max)=>typeof v==='string'?v.trim().slice(0,max):'';
export function createSupport9961({root,readJSON,atomic,serial,body,send,founderEligible}){
 const file=join(root,'support9961.json'),categories=['contact','problem','suggestion'];
 const load=async()=>await readJSON(file)||[];
 const own=(rows,user)=>rows.filter(t=>t.owner===user.id).map(({owner,...t})=>t);
 return async(req,res,path,user)=>{
  if(!path.startsWith('/api/account/support9961/'))return false;
  const route=path.split('/').at(-1),admin=route==='inbox'||route==='reply-admin';
  if(admin&&!founderEligible(user))throw fail(403,'Acceso de fundadora no autorizado.');
  if(req.method==='GET'&&['mine','inbox'].includes(route)){const rows=await load();send(res,200,{tickets:admin?rows:own(rows,user)});return true;}
  if(req.method!=='POST'||!['create','reply','reply-admin'].includes(route))throw fail(405,'Operación no permitida.');
  const input=await body(req,1800000);if(!input||typeof input!=='object')throw fail(400,'Solicitud inválida.');
  await serial('support9961',async()=>{
   const rows=await load(),message=clean(input.message,4000),now=Date.now();
   if(!message)throw fail(400,'Escribe un mensaje.');
   if(route==='create'){
    const subject=clean(input.subject,120);
    if(!subject||!categories.includes(input.category))throw fail(400,'Completa el asunto y categoría.');
    if(rows.length>=2000||rows.filter(t=>t.owner===user.id).length>=100)throw fail(429,'Límite de solicitudes alcanzado.');
    let attachment=null;
    if(input.attachment){
     const m=typeof input.attachment==='string'&&input.attachment.match(/^data:image\/(png|jpeg|webp);base64,([A-Za-z0-9+/]+={0,2})$/);
     if(!m||m[2].length>1400000)throw fail(400,'Adjunta una imagen PNG, JPEG o WebP de hasta 1 MB.');
     const b=Buffer.from(m[2],'base64');
     const valid=m[1]==='png'?b.subarray(0,8).equals(Buffer.from([137,80,78,71,13,10,26,10])):m[1]==='jpeg'?b[0]===255&&b[1]===216&&b[2]===255:b.toString('ascii',0,4)==='RIFF'&&b.toString('ascii',8,12)==='WEBP';
     if(!valid||b.length>1048576)throw fail(400,'Imagen inválida.');
     attachment=input.attachment;
    }
    rows.unshift({id:randomUUID(),owner:user.id,category:input.category,subject,status:'open',created:now,updated:now,messages:[{from:'user',message,at:now,attachment}]});
   }else{
    const t=rows.find(t=>t.id===input.id&&(admin||t.owner===user.id));if(!t)throw fail(404,'Solicitud no encontrada.');
    if(t.messages.length>=100)throw fail(429,'Límite de mensajes alcanzado.');
    t.messages.push({from:admin?'support':'user',message,at:now});t.status=admin&&input.resolve===true?'resolved':'open';t.updated=now;
   }
   if(Buffer.byteLength(JSON.stringify(rows))>48*1024*1024)throw fail(429,'El centro de soporte alcanzó su capacidad.');
   await atomic(file,rows);send(res,200,{tickets:admin?rows:own(rows,user)});
  });return true;
 };
}
