import {budgetConfig9939,createBudget9939} from './ai-budget9939.mjs';
import {mode9939} from './public/benefits9939.js';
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
 if((env.KAIRUMI_PROVIDER9939!=='gemini'&&!/^sk-[A-Za-z0-9_-]{20,250}$/.test(key))||!(/^[A-Za-z0-9][A-Za-z0-9._-]{0,79}$/.test(model)))throw Error('IA nube: configura OPENAI_API_KEY y KAIRUMI_CLOUD_MODEL.');
 const budget=budgetConfig9939(env);const provider=env.KAIRUMI_PROVIDER9939||'openai';for(const m of [env.KAIRUMI_QUICK_MODEL,env.KAIRUMI_ADVANCED_MODEL])if(m&&!/^[A-Za-z0-9][A-Za-z0-9._-]{0,79}$/.test(m))throw Error('Modelo no válido.');if(!['openai','gemini'].includes(provider)||provider==='gemini'&&(!budget||!env.GEMINI_API_KEY||!(/^[A-Za-z0-9_-]{20,250}$/.test(env.GEMINI_API_KEY))))throw Error('Proveedor de piloto inválido.');return {key:provider==='gemini'?env.GEMINI_API_KEY:key,model,freePilot:env.KAIRUMI_FREE_PILOT==='1',...(budget?{budget,provider,quickModel:env.KAIRUMI_QUICK_MODEL||model,advancedModel:env.KAIRUMI_ADVANCED_MODEL||model}:{})};
}
export function createCloudAI650({config,store,directory,fetcher=fetch,now=()=>Date.now()}){
 if(!config)return null;
 const budget=config.budget?createBudget9939({store,file:join(directory,'ai9939-budget.json'),config:config.budget,now}):null;let busy=0,lastSuccess=0;const quotaFile=join(directory,'ai650-quota.json');
 async function reserve(id){
  const day=new Date(now()).toISOString().slice(0,10);let q=await store.readJSON(quotaFile);
  if(q!==null&&(!q||!/^\d{4}-\d{2}-\d{2}$/.test(q.day)||!Number.isInteger(q.total)||q.total<0||q.total>20||!q.accounts||typeof q.accounts!=='object'||Array.isArray(q.accounts)||Object.entries(q.accounts).some(([k,v])=>!(/^[a-f0-9]{64}$/.test(k))||!Number.isInteger(v)||v<1||v>5)||Object.values(q.accounts).reduce((a,b)=>a+b,0)!==q.total))throw fail(503,'Cuota de IA no disponible.');
  if(q&&q.day>day)throw fail(503,'Fecha de cuota no válida.');
  if(!q||q.day!==day)q={day,total:0,accounts:{}};
  if(q.total>=20||(q.accounts[id]||0)>=5)throw fail(429,'Capacidad de IA de hoy agotada. Se renueva a las 00:00 UTC; puedes seguir usando las funciones locales.');
  q.total++;q.accounts[id]=(q.accounts[id]||0)+1;await store.atomic(quotaFile,q);
 }
 const handler=async function cloudAI(req,res,path,account,{body,send,access}){
  if(!cloudPath650(path,req.method))return false;
  if(!/^[a-f0-9]{64}$/.test(account.id))throw fail(401,'Inicia sesión.');
  const route=path.split('/').at(-1);
  if(route==='status'){send(res,200,{configured:true,freePilot:config.freePilot===true||!!budget,model:config.model,provider:budget?'Kairumi (piloto de texto)':'OpenAI (piloto nube)',cloud:true,visionConfigured:false,webConfigured:false,profiles:['quick','balanced','deep'],...(budget?{capacity:await budget.status(account.id,access),budgetPilot:true}:{dailyLimit:5,globalDailyLimit:20})});return true;}
  if(route==='health'){const validated=lastSuccess>0&&now()-lastSuccess<300000;send(res,200,{reachable:validated?true:null,installed:validated?true:null,visionInstalled:false,validated});return true;}
  const raw=await body(req,160000);if(raw?.cloudConsent650!==true)throw fail(403,'Confirma el envío a un proveedor externo.');
  if(raw.image!==undefined||raw.webQuery!==undefined)throw fail(400,'El piloto de nube admite únicamente texto.');
  let cleaned,messages,profile='balanced';try{if(route==='chat'){if(raw.app!=='kundari')throw Error('Aplicación no autorizada.');cleaned=cleanChat(raw);messages=chatPrompt(cleaned);profile=engineProfile545(raw.processingProfile);}else{cleaned=cleanRequest(raw);messages=promptFor(cleaned);}}catch(e){throw fail(400,e.message);}
  if(Buffer.byteLength(JSON.stringify(messages))>120000)throw fail(413,'Contexto demasiado extenso para el piloto.');
  if(busy>=(budget?3:1))throw fail(429,'Hay solicitudes de IA en curso. Intenta nuevamente.');busy++;let ticket=null,usage=null,settled=false;
  const abort=new AbortController();const close=()=>{if(!res.writableEnded)abort.abort();};res.once('close',close);
  try{
   const limit=Math.min(4096,engineOptions545(route,profile).num_predict);const mode=mode9939(route,profile);const model=budget?(mode==='quick'?config.quickModel:config.advancedModel):config.model;const provider=config.provider||'openai';if(budget)ticket=await budget.reserve(account.id,access,mode,Buffer.byteLength(JSON.stringify(messages))+2048,limit,provider,model);else await reserve(account.id);
   const response=await fetcher(provider==='gemini'?'https://generativelanguage.googleapis.com/v1beta/openai/chat/completions':'https://api.openai.com/v1/chat/completions',{method:'POST',redirect:'error',headers:{Authorization:'Bearer '+config.key,'Content-Type':'application/json'},body:JSON.stringify({model,messages,...(provider==='gemini'?{max_tokens:limit}:{store:false,max_completion_tokens:limit}),stream:false,...(route==='generate'&&['cards','quiz'].includes(cleaned.action)?{response_format:{type:'json_object'}}:{})}),signal:AbortSignal.any([abort.signal,AbortSignal.timeout(45000)])});
   if(!response.ok){await response.body?.cancel().catch(()=>{});throw fail(502,'El proveedor de IA no pudo responder. Comprueba su configuración y presupuesto.');}
   const reader=response.body.getReader();let size=0;const chunks=[];try{for(;;){const {done,value}=await reader.read();if(done)break;size+=value.length;if(size>300000)throw Error('Respuesta excesiva.');chunks.push(Buffer.from(value));}}finally{await reader.cancel().catch(()=>{});}
   const result=JSON.parse(Buffer.concat(chunks).toString('utf8')),choice=result.choices?.[0];usage=result.usage;let text=choice?.message?.content;
   if(typeof text!=='string'||!text.trim())throw fail(502,'El proveedor devolvió una respuesta vacía.');
   const truncated=choice.finish_reason!=='stop'||text.length>12000;text=text.slice(0,12000);
   if(route==='generate'&&['cards','quiz'].includes(cleaned.action)){if(truncated)throw fail(422,'Material incompleto. Reduce la cantidad.');try{parseGenerated(text,cleaned.action,cleaned.count);}catch{throw fail(422,'El proveedor no devolvió material válido.');}}
   const metrics={};for(const [src,dst] of [['prompt_tokens','prompt_eval_count'],['completion_tokens','eval_count']])if(Number.isSafeInteger(result.usage?.[src])&&result.usage[src]>=0)metrics[dst]=result.usage[src];
   const missing=route==='chat'?verifyRequirements(cleaned.intent.requirements,text):[];lastSuccess=now();
   if(ticket){await budget.settle(ticket,true,usage);settled=true;}send(res,200,{text,model,engine:{profile,metrics},truncated,...(missing.length?{review:{status:'constraint-failed',issues:missing.map(x=>'Falta texto literal: '+x)}}:raw.review===true?{review:{status:'unavailable',issues:[]}}:{})});
  }catch(e){if(ticket&&!settled){try{await budget.settle(ticket,false,usage);}catch{}}if(!res.destroyed&&!res.headersSent)send(res,e.status||502,{error:e.status?e.message:'No se pudo completar la consulta de IA.'});}finally{busy--;res.removeListener('close',close);}return true;
 };handler.budget9939=budget;return handler;
}
