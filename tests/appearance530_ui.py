from playwright.sync_api import sync_playwright
from pathlib import Path
import re,base64,json
assets={}
root=Path(__file__).resolve().parents[1]/'public'
output=Path('/mnt/data');output.mkdir(exist_ok=True)
sources={p.name:p.read_text() for p in root.glob('*.js') if p.name!='sw.js'}
sources['storage.js']='export const load=async()=>window.__saved,save=async x=>{window.__saved=structuredClone(x)},putBlob=async(id,b)=>{(window.__blobs??=new Map()).set(id,b)},getBlob=async id=>window.__blobs?.get(id)||null,delBlob=async id=>window.__blobs?.delete(id),replaceAll=save,saveWithDeletedBlobs=async(x,ids)=>{if(window.__failDelete)throw Error("Fallo simulado");window.__saved=structuredClone(x);for(const id of ids)window.__blobs?.delete(id)};'
# inline app logo and pet assets referenced directly, preserve source behavior otherwise
for file in ['assets/icon-192.png','assets/logo-referencia.png','assets/kairumi-sun.svg','assets/kundari-mark.svg']:
 data='data:'+('image/svg+xml' if file.endswith('.svg') else 'image/png')+';base64,'+base64.b64encode((root/file).read_bytes()).decode()
 sources['app.js']=sources['app.js'].replace(file,data)
sources['app.js']+='\nwindow.__act=action;window.__state=()=>state;window.__render=render;window.__persist=persist;window.__form=formDialog;window.__health=healthDialog;'
sources['app.js']=sources['app.js'].replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
assets={str(f.relative_to(root)):'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/mascotas').glob('polish-*.png'))+list((root/'assets/mascotas').glob('identity370-*.png'))+[root/'assets/mascotas/cerbero-marcha.png']}
welcome={f.name:base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/welcome362').iterdir())+list((root/'assets/class510').iterdir())}
# Create actual ESM modules in dependency order using blob URLs. No server/navigation needed.
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process']);page=b.new_page(viewport={'width':1440,'height':1050});page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content('<style>'+ (root/'styles.css').read_text()+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>');page.evaluate('''async ({sources,assets,welcome})=>{const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){prop.set.call(this,assets[v]||v)}});const map=new Map();window.__saved=undefined;const ls=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>ls.get(k)??null,setItem:(k,v)=>ls.set(k,v),removeItem:k=>ls.delete(k)}});new MutationObserver(()=>{for(const i of document.images){const a=i.getAttribute('src');if(assets[a])i.src=assets[a];}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});window.fetch=async (u,opts)=>{if(String(u).includes('/api/kairumi/generate'))return new Response(JSON.stringify({text:'Revisión simulada: compara las cavidades con el fragmento.'}));const a=welcome[String(u).split('/').pop()];return a?new Response(Uint8Array.from(atob(a),c=>c.charCodeAt(0))):new Response('{}',{status:404})};function url(n){if(map.has(n))return map.get(n);let s=sources[n];if(!s)throw Error(n);s=s.replace(/(from\\s*['"]|import\\s*['"])(\\.\\/[^'"]+)(['"])/g,(_,a,b,c)=>a+url(b.slice(2))+c);const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));map.set(n,u);return u;}await import(url('app.js'));}''',{'sources':sources,'assets':assets,'welcome':welcome})
 page.wait_for_selector('[data-action=identity-local]',timeout=8000);page.locator('[data-action=identity-local]').click();
 for i in range(3):page.locator('[data-action=onboard-next]').click()
 page.locator('[data-action=onboard-enter]').click();page.wait_for_selector('.k359-progress',timeout=8000);assert page.evaluate('__state().notes.length===0 && __state().files.length===0 && __state().audio.length===0')


 # Optional example and one personal note; check navigation on desktop and phone.
 page.evaluate("__act('go','help')");page.locator('[data-action=w510-install]').click();page.wait_for_selector('[data-action=w510-note]');assert page.evaluate('__saved.notes.length===1 && __blobs.size===2');
 page.evaluate("__act('new-note')");page.wait_for_selector('#editor');page.locator('#note-title').fill('Auditoría personal');page.locator('#editor').fill('Contenido personal para comprobar el guardado.');page.evaluate("__act('go','home')");page.wait_for_function("__saved.notes.some(n=>n.title==='Auditoría personal'&&n.html.includes('Contenido personal'))");
 # All principal pages, both viewport sizes. Use app dispatcher, not direct render.
 routes=['home','spaces','notes','library','audio','agenda','workspace','study','study-classic','learning','focus','pet','kairumi','design','market','billing','settings','help','connect']
 for width,height in [(1440,900),(390,844)]:
  page.set_viewport_size({'width':width,'height':height})
  for route in routes:
   page.evaluate('(route)=>__act("go",route)',route);page.wait_for_timeout(50);actual=page.locator('body').get_attribute('data-view');assert actual==('settings' if route=='billing' else 'templates' if route=='design' else route),(route,actual);assert page.locator('.main').count()==1,route;assert not errors,(route,errors)
  print('19 routes rendered at',width,'px',flush=True)
 # appearance coverage on both dock styles and all sixteen palettes / two modes
 page.set_viewport_size({'width':1440,'height':900});page.evaluate("__act('go','settings')");page.locator('a[href="#ki-appearance"]').click();assert page.locator('#ki-appearance [data-action=theme]').count()==16;assert page.locator('#ki-appearance [data-action=appearance-mode530]').count()==3
 page.evaluate("__state().profile.navPosition336='bottom';__state().profile.dockStyle363='floating';__render()")
 for style in ['floating','continuous']:
  page.evaluate("style=>{__state().profile.dockStyle363=style;__render()}",style)
  for mode in ['light','dark']:
   page.locator(f'[data-action=appearance-mode530][data-id={mode}]').click()
   ids=page.locator('#ki-appearance [data-action=theme]').evaluate_all('(els)=>els.map(e=>e.dataset.id)')
   for ident in ids:
    page.evaluate("id=>__act('theme',id)",ident)
    result=page.evaluate("""()=>{const e=document.querySelector('.k361-dock-item.active'),svg=e.querySelector('svg'),c=getComputedStyle(e),s=getComputedStyle(svg);const rgb=x=>x.match(/\d+/g).slice(0,3).map(Number).map(x=>{x/=255;return x<=.04045?x/12.92:((x+.055)/1.055)**2.4});const lum=x=>rgb(x).reduce((a,v,i)=>a+v*[.2126,.7152,.0722][i],0);const a=lum(c.backgroundColor),b=lum(s.stroke);return {ratio:(Math.max(a,b)+.05)/(Math.min(a,b)+.05),mode:document.body.dataset.appearance}}""");assert result['ratio']>=4.5 and result['mode']==mode,(style,mode,ident,result)
  print('Dock actual computed icon contrast:',style,'32 combinations PASS',flush=True)
 page.locator('a[href="#k287-about"]').click();assert 'Hecho por Kundari' in page.locator('#k287-about').inner_text();assert 'Johana' not in page.locator('#k287-about').inner_text();page.evaluate("__act('go','spaces')");assert page.locator('[data-id=templates]').count()==1;page.locator('[data-id=templates]').click();assert page.locator('.pc-pack').count()==10;assert 'Plantillas' in page.locator('.main h1').first.inner_text();assert not errors,errors
 # Diagnostic UI and deletion rollback/retry with fake atomic storage.
 page.set_viewport_size({'width':1440,'height':900});page.evaluate('__health()');page.wait_for_selector('dialog[open]');assert 'Diagnóstico local' in page.locator('dialog').inner_text();page.screenshot(path=str(output/'Kundari-v0.53.0-Diagnostico.png'));page.keyboard.press('Escape');
 page.evaluate("window.__failDelete=true;window.confirm=()=>true");file=page.evaluate('__state().files[0].id');page.evaluate("async id=>{try{await __act('delete-file',id)}catch(e){}}",file);assert page.evaluate('id=>__saved.files.some(f=>f.id===id)&&__blobs.has(id)',file);page.evaluate('window.__failDelete=false');page.evaluate('__persist()');assert page.evaluate('id=>!__saved.files.some(f=>f.id===id)&&!__blobs.has(id)',file);
 # Double submit while handler pending, only one operation.
 page.evaluate("window.__submits=0;__form('Prueba','<input name=title value=ok>',async()=>{window.__submits++;await new Promise(r=>setTimeout(r,200))});const f=document.querySelector('#dialog-form');f.dispatchEvent(new Event('submit',{bubbles:true,cancelable:true}));f.dispatchEvent(new Event('submit',{bubbles:true,cancelable:true}));");page.wait_for_timeout(350);assert page.evaluate('__submits===1');assert page.evaluate("__saved.notes.some(n=>n.title==='Auditoría personal')");assert not errors,errors;print('Note navigation save, diagnostics, failed delete and retry, double submission: PASS',flush=True);b.close()
