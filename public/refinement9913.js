// UI and update coordination; no data migrations or storage clearing.
export function assistantName9913(profile={}){return String(profile?.petName||'').trim().slice(0,60)||'Kiremi';}
export function copyGuideIcon9913(host,target,fallback=''){
 if(!host)return;const source=target?.matches?.('svg')?target:target?.querySelector?.('svg,.k579-brand-mark,.kn-sidebar-mark,.k544-official-logo');
 if(host._guideSource===source&&host._guideFallback===fallback)return;host._guideFallback=fallback;
 host._guideSource=source||null;host.replaceChildren();
 if(source){const clone=source.cloneNode(true);clone.removeAttribute('id');clone.querySelectorAll('[id]').forEach(x=>x.removeAttribute('id'));clone.removeAttribute('aria-label');clone.setAttribute('aria-hidden','true');host.append(clone);}else if(fallback){host.innerHTML=fallback;}
}
export async function watchUpdates9913({worker,safe,save}){
 try{
 const reg=await worker.register('./sw.js',{updateViaCache:'none'});let controller=worker.controller,changed=false,busy=false,reloading=false;
 const offer=async()=>{if(busy||reloading||!safe())return;if(!changed&&!reg.waiting)return;busy=true;try{if(!await save()||!safe())return;if(changed){reloading=true;location.reload();return;}reg.waiting?.postMessage('KUNDARI_UPDATE_READY');}catch(e){console.warn('Actualización diferida',e);}finally{busy=false;}};
 worker.addEventListener('controllerchange',()=>{const next=worker.controller;if(controller&&next&&controller!==next)changed=true;controller=next;void offer();});
 const check=()=>{if(document.hidden)return;void reg.update().catch(()=>{});void offer();};
 reg.addEventListener('updatefound',()=>reg.installing?.addEventListener('statechange',()=>void offer()));
 document.addEventListener('visibilitychange',check);window.addEventListener('online',check);window.addEventListener('focus',check);
 setInterval(check,30000);setInterval(()=>void offer(),4000);check();
 }catch(e){console.warn('Modo offline:',e);}
}
