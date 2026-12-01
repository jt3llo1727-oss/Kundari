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
assets={str(f.relative_to(root)):'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/mascotas').glob('polish-*.png'))+list((root/'assets/mascotas').glob('identity370-*.png'))+[root/'assets/mascotas/cerbero-marcha.png',root/'assets/mascotas/camaleon-marcha.png']}
welcome={f.name:base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/welcome362').iterdir())+list((root/'assets/class510').iterdir())}
# Create actual ESM modules in dependency order using blob URLs. No server/navigation needed.
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process']);page=b.new_page(viewport={'width':1440,'height':1050});page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content('<style>'+ (root/'styles.css').read_text()+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>');page.evaluate('''async ({sources,assets,welcome})=>{const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){prop.set.call(this,assets[v]||v)}});const map=new Map();window.__saved=undefined;const ls=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>ls.get(k)??null,setItem:(k,v)=>ls.set(k,v),removeItem:k=>ls.delete(k)}});new MutationObserver(()=>{for(const i of document.images){const a=i.getAttribute('src');if(assets[a])i.src=assets[a];}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});window.fetch=async (u,opts)=>{if(String(u).includes('/api/kairumi/generate'))return new Response(JSON.stringify({text:'Revisión simulada: compara las cavidades con el fragmento.'}));const a=welcome[String(u).split('/').pop()];return a?new Response(Uint8Array.from(atob(a),c=>c.charCodeAt(0))):new Response('{}',{status:404})};function url(n){if(map.has(n))return map.get(n);let s=sources[n];if(!s)throw Error(n);s=s.replace(/(from\\s*['"]|import\\s*['"])(\\.\\/[^'"]+)(['"])/g,(_,a,b,c)=>a+url(b.slice(2))+c);const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));map.set(n,u);return u;}await import(url('app.js'));}''',{'sources':sources,'assets':assets,'welcome':welcome})
 page.wait_for_selector('.k534-entry-swatch',timeout=8000)
 page.locator('[data-action=identity-local]').click();page.locator('[data-action=onboard-finish]').click();page.wait_for_selector('.topbar')
 while page.locator('[data-tour=done]').count():page.locator('[data-tour=done]').click()
 page.evaluate("__state().profile.theme='coral';__state().profile.appearanceMode530='light';__state().profile.tour537.active=false;__render()")
 page.evaluate('()=>__act("go","settings")');page.locator('.ki-settings-nav a[href="#ki-appearance"]').click();page.locator('[data-action=k537-dock]').click();page.locator('#k537-dock-edit [data-toggle=focus]').last.click();page.locator('#k537-dock-save').click();assert page.evaluate('__state().profile.dock537.ids.includes("focus")')
 page.evaluate('()=>__act("go","spaces")');page.locator('[data-action=k537-market-templates]').first.click();assert page.locator('#mk-filter-kind').input_value()=='template'
 page.evaluate('()=>__act("go","settings")');page.locator('.ki-settings-nav a[href="#k287-profile"]').click();page.screenshot(path='/mnt/data/Kundari-v0.53.7-Perfil.png')
 noteid=page.evaluate('__state().notes[0].id');page.evaluate('(id)=>__act("open-note",id)',noteid);page.wait_for_selector('#editor');page.wait_for_timeout(500)
 print('editor boxes',page.locator('.writing-document').bounding_box(),page.locator('.editor-wrap').bounding_box(),page.locator('.editor-footer').bounding_box(),page.locator('.tool-dock').bounding_box(),flush=True)
 assert page.locator('.editor-footer').is_visible();y=page.locator('.editor-footer').bounding_box()['y'];assert y<1050
 page.locator('.editor-wrap').evaluate('e=>e.scrollTop=300');assert abs(page.locator('.editor-footer').bounding_box()['y']-y)<2
 page.locator('.editor-wrap').evaluate('e=>e.scrollTop=0');page.screenshot(path='/mnt/data/Kundari-v0.53.7-Editor.png')
 page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(400);assert page.locator('.editor-footer').is_visible();r=page.locator('.editor-footer').bounding_box();print('mobile status',r,flush=True);assert r['y']+r['height']<=page.locator('.bottom-nav').bounding_box()['y'];page.screenshot(path='/mnt/data/Kundari-v0.53.7-Editor-movil.png');page.set_viewport_size({'width':1440,'height':1050});page.wait_for_timeout(300)
 page.evaluate('()=>__act("k26-favorites")');assert page.locator('.k537-fav-preview').is_visible();page.screenshot(path='/mnt/data/Kundari-v0.53.7-Herramientas.png');page.locator('[data-action=close]').last.click()
 page.evaluate('()=>{__state().profile.navPosition336="bottom";__render()}');page.wait_for_timeout(200);dock=page.locator('.k361-dock [data-id=home]');assert dock.is_visible();dock.hover();page.mouse.down();page.wait_for_timeout(700);page.mouse.up();assert page.locator('#k537-dock-edit').is_visible();page.locator('[data-action=close]').last.click();page.evaluate('()=>{__state().profile.navPosition336="left";__render()}');
 page.evaluate('()=>__act("go","notes")');page.evaluate('(id)=>__act("kr-note-menu",id)',noteid);assert page.get_by_text('Eliminar apunte',exact=True).is_visible();page.on('dialog',lambda d:d.accept());page.get_by_text('Eliminar apunte',exact=True).click();page.wait_for_timeout(200);assert page.evaluate('(id)=>__state().trash.some(x=>x.note.id===id)',noteid)
 print('errors',errors,flush=True);assert not errors
 b.close()
