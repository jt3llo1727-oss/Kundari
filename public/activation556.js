// Explicit smoke test through the same Kundari chat API. No history, memory or documents.
export async function testChat556(request=globalThis.fetch){
 const start=Date.now();
 try{
 const r=await request('/api/kairumi/chat',{method:'POST',cache:'no-store',headers:{'Content-Type':'application/json'},body:JSON.stringify({app:'kundari',messages:[{role:'user',content:'Responde en español con una frase corta de saludo.'}],processingProfile:'quick'}),signal:AbortSignal.timeout(190000)});
 const d=await r.json();if(!r.ok)return {ok:false,detail:String(d?.error||`Error ${r.status}`).slice(0,350)};
 if(typeof d?.text!=='string'||!d.text.trim())return {ok:false,detail:'El motor no devolvió texto.'};
 if(d.truncated)return {ok:false,detail:'El motor devolvió una respuesta incompleta.'};
 return {ok:true,text:d.text.slice(0,500),model:String(d.model||'').slice(0,128),seconds:Math.round((Date.now()-start)/100)/10};
 }catch{return {ok:false,detail:'No se pudo completar la prueba. Comprueba que Kundari y Ollama estén abiertos.'};}
}
export function mountActivation556(root,request){
 const b=root.querySelector('[data-activation-test]'),out=root.querySelector('[data-activation-result]');if(!b||!out)return;
 b.addEventListener('click',async()=>{b.disabled=true;out.textContent='Consultando el modelo real; no se envían tus apuntes ni se guarda este mensaje…';const r=await testChat556(request);if(!root.isConnected)return;out.replaceChildren();const h=document.createElement('strong');h.textContent=r.ok?`Respuesta recibida · ${r.seconds} s`:'Prueba no superada';const p=document.createElement('p');p.textContent=r.ok?r.text:r.detail;out.append(h,p);if(r.ok&&r.model){const m=document.createElement('small');m.textContent='Modelo: '+r.model;out.append(m);}b.disabled=false;});
}
