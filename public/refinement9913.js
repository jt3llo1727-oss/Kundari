// UI and update coordination; no data migrations or storage clearing.
export function assistantName9913(profile={}){return String(profile?.petName||'').trim().slice(0,60)||'Kiremi';}
export function copyGuideIcon9913(host,target,fallback=''){
 if(!host)return;const source=target?.matches?.('svg')?target:target?.querySelector?.('svg,.k579-brand-mark,.kn-sidebar-mark,.k544-official-logo');
 if(host._guideSource===source&&host._guideFallback===fallback)return;host._guideFallback=fallback;
 host._guideSource=source||null;host.replaceChildren();
 if(source){const clone=source.cloneNode(true);clone.removeAttribute('id');clone.querySelectorAll('[id]').forEach(x=>x.removeAttribute('id'));clone.removeAttribute('aria-label');clone.setAttribute('aria-hidden','true');host.append(clone);}else if(fallback){host.innerHTML=fallback;}
}
export function newerRelease9915(current,remote){
 const valid=x=>typeof x==='string'&&/^\d+\.\d+\.\d+$/.test(x);if(!valid(current)||!valid(remote))return false;
 const a=current.split('.').map(Number),b=remote.split('.').map(Number);for(let i=0;i<3;i++){if(a[i]!==b[i])return b[i]>a[i];}return false;
}
export async function watchUpdates9913({worker,safe,save}){
 const current=document.documentElement.dataset.kundariRelease;let reg,remote='',busy=false,checking=false,reloading=false;
 const offer=async()=>{if(busy||reloading||!safe()||!newerRelease9915(current,remote))return;busy=true;try{
  if(!await save()||!safe())return;if(!newerRelease9915(current,remote))return;
  // At most one reload per target within a minute, even if an old browser still serves a cached shell.
  const key='kundari.update-attempt.'+remote;try{if(Date.now()-Number(sessionStorage.getItem(key)||0)<60000)return;sessionStorage.setItem(key,String(Date.now()));}catch{}
  reloading=true;location.reload();
 }catch(e){reloading=false;console.warn('Actualización diferida',e);}finally{busy=false;}};
 const check=async()=>{if(document.hidden||checking||reloading)return;checking=true;try{
  const response=await fetch('/release.json',{cache:'no-store',credentials:'same-origin'});if(response.ok){const data=await response.json();remote=data.version||'';}
  if(reg&&newerRelease9915(current,remote)){await reg.update();reg.waiting?.postMessage('KUNDARI_UPDATE_READY');}
 }catch{}finally{checking=false;void offer();}};
 const warm=()=>{try{worker.controller?.postMessage('KUNDARI_CACHE_WARM');reg?.active?.postMessage('KUNDARI_CACHE_WARM');}catch{}};
 worker?.addEventListener('controllerchange',()=>{warm();void check();});
 document.addEventListener('visibilitychange',check);window.addEventListener('online',check);window.addEventListener('focus',check);
 setInterval(check,30000);setInterval(()=>void offer(),4000);void check();
 try{if(worker){reg=await worker.register('/sw.js',{updateViaCache:'none'});warm();reg.addEventListener('updatefound',()=>reg.installing?.addEventListener('statechange',()=>void check()));void check();}}catch(e){console.warn('Modo offline:',e);}
}
