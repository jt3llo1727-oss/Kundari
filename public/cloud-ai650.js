import {currentScope569} from './scope569.js';
// Only the private hosted pilot uses these authenticated routes. Local Ollama is unchanged.
export function cloudRequest650(request=globalThis.fetch,{hostname=globalThis.location?.hostname||'',scope=currentScope569,confirmSend=globalThis.confirm,checkAccess=false,onPremium=()=>{},allowFreePilot=false,consent=null}={}){
 if(!/^[a-z0-9][a-z0-9-]*\.onrender\.com$/.test(hostname))return request;
 return async(path,options={})=>{
  const match=typeof path==='string'&&path.match(/^\/api\/kairumi\/(status|health|chat|generate|memory)$/);if(!match)return request(path,options);
  const route=match[1],method=options.method||'GET',s=scope();
  if(!s.startsWith('account:'))return Response.json({configured:false,error:'Inicia sesión para usar Kairumi en la nube.'},{status:401});
  if(route==='memory')return Response.json({items:[]}); // Never automatically send a second request to an external provider.
  const headers=new Headers(options.headers);headers.set('X-Kundari-Account','1');headers.set('X-Kundari-Scope',s);
  if(method==='POST'){
   if(checkAccess){let access;try{const r=await request('/api/account/status',{credentials:'same-origin',cache:'no-store'});if(!r.ok)throw Error();access=(await r.json()).access;}catch{return Response.json({error:'No se pudo comprobar tu acceso. Intenta de nuevo.'},{status:503});}if(!access?.active||access.end&&access.end<=Date.now()){let free=false;if(allowFreePilot){try{const status=await request('/api/account/kairumi/status',{headers,credentials:'same-origin',cache:'no-store'});free=status.ok&&(await status.json()).freePilot===true;}catch{}}if(!free){onPremium();return Response.json({error:'Esta función requiere una membresía activa.'},{status:403});}}}
   if(!['chat','generate'].includes(route))return Response.json({error:'Función de nube no disponible.'},{status:403});
   if(consent ? !(await consent({scope:s,signal:options.signal})) : !confirmSend?.('Kairumi en la nube: se enviará el texto, el historial reciente y el contexto seleccionado al proveedor de IA configurado para responder. Evita datos sensibles. Esta consulta consume presupuesto de la beta. ¿Continuar?'))return Response.json({error:'Envío a la nube cancelado.'},{status:403});
   if(scope()!==s||options.signal?.aborted)return Response.json({error:'Envío cancelado.'},{status:403});
   options={...options,body:JSON.stringify({...JSON.parse(options.body),cloudConsent650:true})};
  }
  return request('/api/account/kairumi/'+route,{...options,headers,credentials:'same-origin',cache:'no-store'});
 };
}
