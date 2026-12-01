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
 page.locator('[data-action=onboard-enter]').click();page.wait_for_selector('.k359-progress',timeout=8000)



 page.evaluate("__act('new-note')");page.wait_for_selector('#editor');page.locator('#note-title').fill('Prueba de fondo');page.locator('#editor').fill('Texto que debe conservarse.');
 for width,height in [(1440,1000),(390,844)]:
  page.set_viewport_size({'width':width,'height':height});page.locator('.k532-design-strip [data-action=k315-background]').click();page.wait_for_selector('.k532-bg-form');assert page.locator('#k315-bg-file').count()==1
  page.locator('[data-bg315=dawn]').click();assert page.locator('[data-bg315=dawn]').get_attribute('aria-pressed')=='true'
  page.locator('.k532-bg-details').last.locator('summary').click();page.locator('input[name=opacity]').fill('65');assert '65 %' in page.locator('input[name=opacity]').locator('..').inner_text()
  page.locator('#dialog-form button[type=submit]').click();page.wait_for_function('!document.querySelector("dialog").open');assert page.locator('.editor-wrap').get_attribute('data-k315-backdrop')=='dawn'
  assert 'Texto que debe conservarse.' in page.locator('#editor').inner_text()
  page.locator('.k532-design-strip [data-action=creative-paper]').click();assert 'Papel y paleta' in page.locator('dialog').inner_text();page.keyboard.press('Escape')
  print('Fondo, papel y contenido conservado:',width,flush=True)
 page.set_viewport_size({'width':1440,'height':1000});page.locator('.k532-design-strip [data-action=k315-background]').click();page.locator('#k315-bg-file').set_input_files(str(root/'assets/icon-192.png'));page.wait_for_function('document.querySelector("#k532-image-status").textContent==="Imagen seleccionada"');page.locator('#dialog-form button[type=submit]').click();page.wait_for_function('!document.querySelector("dialog").open');assert page.locator('.editor-wrap').get_attribute('data-k315-backdrop')=='custom';assert page.evaluate('__state().notes.some(n=>n.backdrop315?.image?.startsWith("data:image/jpeg"))');page.screenshot(path='/mnt/data/Kundari-v0.53.2-Editor.png');page.locator('.k532-design-strip [data-action=k315-background]').click();page.wait_for_timeout(500);page.evaluate('document.querySelector("#modal").scrollTop=0');page.screenshot(path='/mnt/data/Kundari-v0.53.2-Fondo.png');page.keyboard.press('Escape');page.evaluate("__act('go','home')");page.wait_for_selector('.k532-linear');positions=page.locator('.k532-linear > *').evaluate_all('els=>els.map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.bottom]})');assert all(abs(x[0]-positions[0][0])<2 and abs(x[2]-positions[0][2])<2 for x in positions),positions;assert all(a[3]<=b[1] for a,b in zip(positions,positions[1:])),positions;assert not errors,errors;print('Imagen local y organización lineal: PASS',flush=True);b.close()
