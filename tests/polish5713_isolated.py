from playwright.sync_api import sync_playwright
from pathlib import Path
import re,base64,json
assets={}
root=Path(__file__).resolve().parents[1]/'public'
output=Path('/mnt/data');output.mkdir(exist_ok=True)
sources={p.name:p.read_text() for p in root.glob('*.js') if p.name!='sw.js'}
sources['storage.js']='export const load=async()=>window.__saved,save=async x=>{window.__saved=structuredClone(x)},putBlob=async(id,b)=>{(window.__blobs??=new Map()).set(id,b)},getBlob=async id=>window.__blobs?.get(id)||null,delBlob=async id=>window.__blobs?.delete(id),replaceAll=save,saveWithDeletedBlobs=async(x,ids)=>{if(window.__failDelete)throw Error("Fallo simulado");window.__saved=structuredClone(x);for(const id of ids)window.__blobs?.delete(id)};'
# inline app logo and pet assets referenced directly, preserve source behavior otherwise
for file in ['assets/icon-192.png','assets/icon.svg','assets/logo-referencia.png','assets/kairumi-sun.svg','assets/kundari-mark.svg']:
 data='data:'+('image/svg+xml' if file.endswith('.svg') else 'image/png')+';base64,'+base64.b64encode((root/file).read_bytes()).decode()
 sources['app.js']=sources['app.js'].replace(file,data)
sources['app.js']+='\nwindow.__go=go;window.__act=action;window.__state=()=>state;window.__render=render;window.__persist=persist;window.__form=formDialog;window.__health=healthDialog;'
sources['app.js']=sources['app.js'].replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
assets={str(f.relative_to(root)):'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/mascotas').glob('polish-*.png'))+list((root/'assets/mascotas').glob('identity370-*.png'))+[root/'assets/mascotas/cerbero-marcha.png',root/'assets/mascotas/camaleon-marcha.png']}
welcome={f.name:base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/welcome362').iterdir())+list((root/'assets/class510').iterdir())}
# Create actual ESM modules in dependency order using blob URLs. No server/navigation needed.
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process']);page=b.new_page(viewport={'width':1440,'height':900});page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content('<link rel="icon" href="data:,"/><style>'+ (root/'styles.css').read_text().replace('assets/kundari-official-mask544.png','data:image/png;base64,'+base64.b64encode((root/'assets/kundari-official-mask544.png').read_bytes()).decode())+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>');page.evaluate('''async ({sources,assets,welcome})=>{const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){prop.set.call(this,assets[v]||v)}});const map=new Map();window.__saved=undefined;const ls=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>ls.get(k)??null,setItem:(k,v)=>ls.set(k,v),removeItem:k=>ls.delete(k)}});new MutationObserver(()=>{for(const i of document.images){const a=i.getAttribute('src');if(assets[a])i.src=assets[a];}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});window.fetch=async (u,opts)=>{if(String(u).includes('/api/kairumi/generate'))return new Response(JSON.stringify({text:'Revisión simulada: compara las cavidades con el fragmento.'}));const a=welcome[String(u).split('/').pop()];return a?new Response(Uint8Array.from(atob(a),c=>c.charCodeAt(0))):new Response('{}',{status:404})};function url(n){if(map.has(n))return map.get(n);let s=sources[n];if(!s)throw Error(n);s=s.replace(/(from\\s*['"]|import\\s*['"])(\\.\\/[^'"]+)(['"])/g,(_,a,b,c)=>a+url(b.slice(2))+c);const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));map.set(n,u);return u;}await import(url('app.js'));}''',{'sources':sources,'assets':assets,'welcome':welcome})
 page.wait_for_selector('.ki-entry-card',timeout=8000);page.locator('[data-action=identity-local]').click();page.locator('[data-action=onboard-finish]').click();page.wait_for_timeout(300)
 page.evaluate("__state().profile.tour537.active=false;__state().profile.pet='Sin mascota';__state().profile.editorToolLayout='top';__state().profile.editorFocus=false;__render()")


 page.evaluate("window.__savedCount=0; __form('Nueva prueba','<label>Nombre<input name=nombre required></label>',()=>{window.__savedCount++})")
 for w in (320,390,760,1024,1440):
  page.set_viewport_size({'width':w,'height':900});page.wait_for_timeout(180)
  d=page.locator('#modal'); assert d.is_visible();assert page.locator('.k5713-form-actions').is_visible();assert not page.locator('.k3310-dialog-footer').is_visible()
  assert d.evaluate('e=>{const r=e.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth&&r.top>=0&&r.bottom<=innerHeight}'),w
  for btn in page.locator('.k5713-form-actions button').all():assert btn.evaluate('e=>e.getBoundingClientRect().height>=44'),w
  if w in (390,1440):page.screenshot(path=str(output/f'Kundari-05713-form-{w}.png'))
  print('form viewport',w,'OK',flush=True)
 page.locator('.k5713-form-actions button[data-action=close]').click();assert not page.locator('#modal').is_visible();assert page.evaluate('window.__savedCount')==0
 page.evaluate("__form('Editar prueba','<label>Nombre<input name=nombre required></label>',()=>{window.__savedCount++})");page.locator('#dialog-form input').fill('Prueba');page.locator('#dialog-form button[type=submit]').click();assert not page.locator('#modal').is_visible();assert page.evaluate('window.__savedCount')==1
 page.evaluate("__act('k539-more')")
 page.wait_for_selector('#modal .k539-more');assert not page.locator('.k3310-dialog-footer').is_visible();assert page.locator('#modal').evaluate("e=>!e.classList.contains('k5713-form-dialog')")
 for w in (390,1440):
  page.set_viewport_size({'width':w,'height':900});page.wait_for_timeout(180);page.screenshot(path=str(output/f'Kundari-05713-menu-{w}.png'))
  assert page.locator('#modal').evaluate('e=>{const r=e.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth&&r.top>=0&&r.bottom<=innerHeight}'),w
 page.emulate_media(reduced_motion='reduce');assert page.locator('#modal').evaluate("e=>getComputedStyle(e).animationName")=='none'
 page.locator('#modal>.k3310-close').click();assert not page.locator('#modal').is_visible()
 assert not errors,errors
 b.close()
