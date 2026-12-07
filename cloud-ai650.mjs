// Private, single-instance cloud AI pilot. No public route, no real user billing.
import {join} from 'node:path';
import {cleanChat,chatPrompt} from './public/kairumi-core.js';
import {cleanRequest,promptFor,parseGenerated} from './public/kairumi-model.js';
import {engineProfile545,engineOptions545} from './public/kairumi-engine545.js';
import {verifyRequirements} from './public/kairumi-review.js';
const fail=(status,message)=>Object.assign(Error(message),{status});
export const cloudPath650=(path,method)=>/^\/api\/account\/kairumi\/(status|health)$/.test(path)?method==='GET':/^\/api\/account\/kairumi\/(chat|generate)$/.test(path)&&method==='POST';
export function cloudAIConfig650(env=process.env){
 const mode=env.KAIRUMI_CLOUD_AI||'off';if(mode==='off')return null;
 if(mode!=='openai-pilot'||env.KUNDARI_CLOUD_MODE!=='account-pilot')throw Error('IA nube: requiere account-pilot y openai-pilot.');
 const key=env.OPENAI_API_KEY||'',model=env.KAIRUMI_CLOUD_MODEL||'';
 if(!/^sk-[A-Za-z0-9_-]{20,250}$/.test(key)||!(/^[A-Za-z0-9][A-Za-z0-9._-]{0,79}$/.test(model)))throw Error('IA nube: configura OPENAI_API_KEY y KAIRUMI_CLOUD_MODEL.');
 return {key,model,freePilot:env.KAIRUMI_FREE_PILOT==='1'};
}
export function createCloudAI650({config,store,directory,fetcher=fetch,now=()=>Date.now()}){
 if(!config)return null;
 let busy=false,lastSuccess=0;const quotaFile=join(directory,'ai650-quota.json');
 async function readQuota(){
  const day=new Date(now()).toISOString().slice(0,10);let q=await store.readJSON(quotaFile);
  if(q!==null&&(!q||!/^\d{4}-\d{2}-\d{2}$/.test(q.day)||!Number.isInteger(q.total)||q.total<0||q.total>20||!q.accounts||typeof q.accounts!=='object'||Array.isArray(q.accounts)||Object.entries(q.accounts).some(([k,v])=>!(/^[a-f0-9]{64}$/.test(k))||!Number.isInteger(v)||v<1||v>5)||Object.values(q.accounts).reduce((a,b)=>a+b,0)!==q.total))throw fail(503,'Cuota de IA no disponible.');
  if(q&&q.day>day)throw fail(503,'Fecha de cuota no válida.');
  if(q&&q.history!==undefined&&(!Array.isArray(q.history)||q.history.length>30||q.history.some(x=>!x||!/^\d{4}-\d{2}-\d{2}$/.test(x.day)||!x.accounts||Object.entries(x.accounts).some(([k,v])=>!(/^[a-f0-9]{64}$/.test(k))||!Number.isInteger(v)||v<1||v>5))))throw fail(503,'Historial de cuota inválido.');
  if(q&&q.completed!==undefined&&(!q.completed||typeof q.completed!=='object'||Array.isArray(q.completed)||Object.entries(q.completed).some(([k,v])=>!q.accounts[k]||!v||['quick','balanced','deep'].some(p=>!Number.isInteger(v[p])||v[p]<0)||v.quick+v.balanced+v.deep>q.accounts[k])))throw fail(503,'Detalle de cuota inválido.');
  if(!q||q.day!==day){const history=q?[...(q.history||[]),{day:q.day,accounts:q.accounts}].filter(x=>Date.parse(x.day)>=Date.parse(day)-29*86400000).slice(-29):[];q={day,total:0,accounts:{},history,completed:{}};}
  return q;
 }
 async function reserve(id){
  const q=await readQuota();
  if(q.total>=20||(q.accounts[id]||0)>=5)throw fail(429,'Capacidad de IA de hoy agotada. Se renueva a las 00:00 UTC; puedes seguir usando las funciones locales.');
  q.total++;q.accounts[id]=(q.accounts[id]||0)+1;await store.atomic(quotaFile,q);return q;
 }
 return async function cloudAI(req,res,path,account,{body,send}){
  if(!cloudPath650(path,req.method))return false;
  if(!/^[a-f0-9]{64}$/.test(account.id))throw fail(401,'Inicia sesión.');
  const route=path.split('/').at(-1);
  if(route==='status'){const q=await readQuota();const used=q.accounts[account.id]||0,resetAt=Date.parse(q.day+'T00:00:00Z')+86400000;send(res,200,{usage:{used,limit:5,remaining:Math.min(5-used,20-q.total),resetAt,available:account.cloudAccess9950===true,kind:'attempts',completed:q.completed?.[account.id]||null,history:(q.history||[]).filter(x=>x.accounts[account.id]).map(x=>({day:x.day,used:x.accounts[account.id]}))},configured:true,freePilot:config.freePilot===true,model:config.model,provider:'OpenAI (piloto nube)',cloud:true,visionConfigured:false,webConfigured:false,profiles:['quick','balanced','deep'],dailyLimit:5,globalDailyLimit:20});return true;}
  if(route==='health'){const validated=lastSuccess>0&&now()-lastSuccess<300000;send(res,200,{reachable:validated?true:null,installed:validated?true:null,visionInstalled:false,validated});return true;}
  const raw=await body(req,160000);if(raw?.cloudConsent650!==true)throw fail(403,'Confirma el envío a un proveedor externo.');
  if(raw.image!==undefined||raw.webQuery!==undefined)throw fail(400,'El piloto de nube admite únicamente texto.');
  let cleaned,messages,profile='balanced';try{if(route==='chat'){if(raw.app!=='kundari')throw Error('Aplicación no autorizada.');cleaned=cleanChat(raw);messages=chatPrompt(cleaned);profile=engineProfile545(raw.processingProfile);}else{cleaned=cleanRequest(raw);messages=promptFor(cleaned);}}catch(e){throw fail(400,e.message);}
  if(Buffer.byteLength(JSON.stringify(messages))>120000)throw fail(413,'Contexto demasiado extenso para el piloto.');
  if(busy)throw fail(429,'Hay una solicitud de IA en curso.');busy=true;
  const abort=new AbortController();const close=()=>{if(!res.writableEnded)abort.abort();};res.once('close',close);
  try{
   const reserved=await reserve(account.id); // Count all attempted calls, even errors. Fail closed if quota cannot persist.
   const limit=Math.min(4096,engineOptions545(route,profile).num_predict);
   const response=await fetcher('https://api.openai.com/v1/chat/completions',{method:'POST',redirect:'error',headers:{Authorization:'Bearer '+config.key,'Content-Type':'application/json'},body:JSON.stringify({model:config.model,messages,store:false,stream:false,max_completion_tokens:limit,...(route==='generate'&&['cards','quiz'].includes(cleaned.action)?{response_format:{type:'json_object'}}:{})}),signal:AbortSignal.any([abort.signal,AbortSignal.timeout(45000)])});
   if(!response.ok){await response.body?.cancel().catch(()=>{});throw fail(502,'El proveedor de IA no pudo responder. Comprueba su configuración y presupuesto.');}
   const reader=response.body.getReader();let size=0;const chunks=[];try{for(;;){const {done,value}=await reader.read();if(done)break;size+=value.length;if(size>300000)throw Error('Respuesta excesiva.');chunks.push(Buffer.from(value));}}finally{await reader.cancel().catch(()=>{});}
   const result=JSON.parse(Buffer.concat(chunks).toString('utf8')),choice=result.choices?.[0];let text=choice?.message?.content;
   if(typeof text!=='string'||!text.trim())throw fail(502,'El proveedor devolvió una respuesta vacía.');
   const truncated=choice.finish_reason!=='stop'||text.length>12000;text=text.slice(0,12000);
   if(route==='generate'&&['cards','quiz'].includes(cleaned.action)){if(truncated)throw fail(422,'Material incompleto. Reduce la cantidad.');try{parseGenerated(text,cleaned.action,cleaned.count);}catch{throw fail(422,'El proveedor no devolvió material válido.');}}
   const metrics={};for(const [src,dst] of [['prompt_tokens','prompt_eval_count'],['completion_tokens','eval_count']])if(Number.isSafeInteger(result.usage?.[src])&&result.usage[src]>=0)metrics[dst]=result.usage[src];
   const missing=route==='chat'?verifyRequirements(cleaned.intent.requirements,text):[];lastSuccess=now();
   // The reservation is durable before provider execution. Record completed responses only.
   reserved.completed ||= {};const counts=reserved.completed[account.id]||{quick:0,balanced:0,deep:0};counts[profile]++;reserved.completed[account.id]=counts;
   try{await store.atomic(quotaFile,reserved);}catch{} // do not discard a valid answer if breakdown persistence fails
   send(res,200,{text,model:config.model,engine:{profile,metrics},truncated,...(missing.length?{review:{status:'constraint-failed',issues:missing.map(x=>'Falta texto literal: '+x)}}:raw.review===true?{review:{status:'unavailable',issues:[]}}:{})});
  }catch(e){if(!res.destroyed&&!res.headersSent)send(res,e.status||502,{error:e.status?e.message:'No se pudo completar la consulta de IA.'});}finally{busy=false;res.removeListener('close',close);}return true;
 };
}
