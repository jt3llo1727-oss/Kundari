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
sources['app.js']+='\nwindow.__act=action;window.__state=()=>state;window.__render=render;window.__persist=persist;window.__form=formDialog;window.__health=healthDialog;'
sources['app.js']=sources['app.js'].replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
assets={str(f.relative_to(root)):'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/mascotas').glob('polish-*.png'))+list((root/'assets/mascotas').glob('identity370-*.png'))+[root/'assets/mascotas/cerbero-marcha.png',root/'assets/mascotas/camaleon-marcha.png']}
welcome={f.name:base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/welcome362').iterdir())+list((root/'assets/class510').iterdir())}
# Create actual ESM modules in dependency order using blob URLs. No server/navigation needed.
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process']);page=b.new_page(viewport={'width':1440,'height':1050});page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content('<style>'+ (root/'styles.css').read_text()+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>');page.evaluate('''async ({sources,assets,welcome})=>{const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){prop.set.call(this,assets[v]||v)}});const map=new Map();window.__saved=undefined;const ls=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>ls.get(k)??null,setItem:(k,v)=>ls.set(k,v),removeItem:k=>ls.delete(k)}});new MutationObserver(()=>{for(const i of document.images){const a=i.getAttribute('src');if(assets[a])i.src=assets[a];}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});window.fetch=async (u,opts)=>{if(String(u).includes('/api/kairumi/generate'))return new Response(JSON.stringify({text:'Revisión simulada: compara las cavidades con el fragmento.'}));const a=welcome[String(u).split('/').pop()];return a?new Response(Uint8Array.from(atob(a),c=>c.charCodeAt(0))):new Response('{}',{status:404})};function url(n){if(map.has(n))return map.get(n);let s=sources[n];if(!s)throw Error(n);s=s.replace(/(from\\s*['"]|import\\s*['"])(\\.\\/[^'"]+)(['"])/g,(_,a,b,c)=>a+url(b.slice(2))+c);const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));map.set(n,u);return u;}await import(url('app.js'));}''',{'sources':sources,'assets':assets,'welcome':welcome})
 page.wait_for_selector('.k534-entry-swatch',timeout=8000)
 page.locator('[data-action=identity-local]').click();page.locator('[data-action=onboard-finish]').click();page.wait_for_selector('.k538-spotlight');assert page.locator('.k538-ring').is_visible();assert page.locator('.k538-shade').count()==4
 while page.locator('[data-tour=done]').count():page.locator('[data-tour=done]').click()
 page.evaluate("__state().profile.tour537.active=false;__render()")
 page.evaluate('()=>__act("go","settings")')
 assert page.locator('a[href="#pet-settings"]').count()==0
 assert page.locator('#pet-settings').count()==0
 assert page.locator('.k539-profile-private').is_visible();page.screenshot(path='/mnt/data/Kundari-v0.53.9-Perfil.png')
 page.locator('a[href="#k287-about"]').click();assert page.locator('.k539-letter').is_visible()
 page.screenshot(path='/mnt/data/Kundari-v0.53.9-Acerca.png')
 page.locator('a[href="#k287-referrals"]').click();assert page.locator('.k539-coming').is_visible()
 page.screenshot(path='/mnt/data/Kundari-v0.53.9-Invita.png')
 page.evaluate('()=>__act("go","pet")');page.locator('[data-action=k374-pet-tab][data-id=identity]').last.click();assert page.locator('#pet-name').is_visible();page.locator('[data-action=choose-pet][data-id=Hurón]').click();assert page.locator('[data-petpref=movement]').count()==0
 page.locator('[data-action=k374-pet-tab][data-id=motion]').click();sw=page.locator('[data-petpref=movement]');assert sw.is_visible()
 if not sw.is_checked():sw.click()
 assert sw.is_checked();print('active switch',sw.evaluate('e=>getComputedStyle(e).backgroundColor'),flush=True)
 page.screenshot(path='/mnt/data/Kundari-v0.53.9-Movimiento.png')
 sw.click();assert not sw.is_checked();print('inactive switch',sw.evaluate('e=>getComputedStyle(e).backgroundColor'),flush=True)
 page.locator('[data-action=k374-pet-tab][data-id=world]').click();assert page.get_by_text('Adorno visual',exact=True).count()==0;assert page.locator('.k539-accessories').count()==1;page.locator('.k539-accessories summary').click();assert page.locator('.k372-accessory-grid').is_visible()
 page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(400)
 page.locator('.bottom-nav [data-action=k539-more]').click();assert page.locator('.k539-more').is_visible();page.screenshot(path='/mnt/data/Kundari-v0.53.9-Mas.png');page.locator('.k539-more [data-action=k539-referrals]').click();assert page.locator('.k539-coming').is_visible()
 print('errors',errors,flush=True);assert not errors
 b.close()
