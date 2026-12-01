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

 page.evaluate("""()=>{const s=__state();s.profile.pet='Sin mascota';s.notes.push({id:'parent540',title:'Fisiología cardíaca',folder:'',html:'<h2>Función del corazón</h2><p>El corazón bombea sangre. Su actividad permite la circulación.</p><p>Contenido que debe conservarse.</p>',mode:'vertical',updated:Date.now(),favorite:false},{id:'child540',parentId:'parent540',title:'Ciclo cardíaco',folder:'',html:'<p>Sístole y diástole.</p>',mode:'vertical',updated:Date.now(),favorite:false});__act('open-note','parent540')}""")
 page.wait_for_selector('#note-title');page.wait_for_timeout(400)
 assert page.locator('#paper-track > #note-title').is_visible();assert page.locator('.editor-head').count()==0
 print('desktop bounds',page.evaluate("""()=>Object.fromEntries(['.topbar','.editor-wrap','#note-title','#editor','.k215-sheet','.editor-footer'].map(s=>[s,document.querySelector(s).getBoundingClientRect().toJSON()]))"""),flush=True)
 page.screenshot(path='/mnt/data/Kundari-v0.54.0-Editor.png')
 page.locator('#note-title').fill('Fisiología del corazón');page.wait_for_timeout(150)
 assert page.evaluate("__state().notes.find(n=>n.id==='parent540').title")=='Fisiología del corazón'
 assert 'Fisiología del corazón' not in page.evaluate("__state().notes.find(n=>n.id==='parent540').html")
 page.evaluate("__act('open-note','child540')");page.locator('.k540-up').click();assert page.locator('#note-title').input_value()=='Fisiología del corazón'
 page.locator('.k540-docs>summary').click();assert page.locator('.k540-doc-row').count()>=2;page.locator('.k540-doc-row[data-doc-id=child540] [data-action=open-note]').click();assert page.locator('#note-title').input_value()=='Ciclo cardíaco'
 page.locator('.k540-document-menu>summary').click();assert page.locator('.k540-actions').is_visible();page.locator('.k540-title-style>summary').click();page.locator('[data-title540=align]').select_option('center');assert page.locator('#note-title').evaluate('e=>getComputedStyle(e).textAlign')=='center';page.locator('.k540-title-style>summary').click();page.locator('.k537-view-options>summary').click();assert page.locator('.k281-view-area').is_visible();page.screenshot(path='/mnt/data/Kundari-v0.54.0-Menu.png');page.locator('.k540-document-menu>summary').click()
 page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(400);assert page.locator('.mobilebar .k540-docs').is_visible();assert page.locator('.mobilebar .k540-up').is_visible();print('mobile bounds',page.evaluate("""()=>Object.fromEntries(['.mobilebar','.editor-wrap','#note-title','.editor-footer'].map(s=>[s,document.querySelector(s).getBoundingClientRect().toJSON()]))"""),flush=True);page.screenshot(path='/mnt/data/Kundari-v0.54.0-Movil.png');page.locator('.k540-up').click();assert page.locator('#note-title').input_value()=='Fisiología del corazón';page.locator('.k540-document-menu>summary').click();page.locator('.k540-exit').click();assert page.locator('#editor').count()==0

 page.set_viewport_size({'width':1440,'height':1050});page.evaluate("__act('open-note','parent540')");page.wait_for_selector('#note-title');
 for mode in ['continuous','paged','vertical']:
  page.evaluate("""mode=>{const n=__state().notes.find(n=>n.id==='parent540');n.mode=mode;n.sheetFit='manual';__render()}""",mode);page.wait_for_timeout(150);assert page.locator('#note-title').is_visible();assert 'Contenido que debe conservarse' in page.locator('#editor').inner_text();assert page.locator('#note-title').input_value()=='Fisiología del corazón'
  dims=page.evaluate("""()=>{const t=document.querySelector('#note-title').getBoundingClientRect(),ed=document.querySelector('#editor'),b=ed.querySelector('h2').getBoundingClientRect();return {titleBottom:t.bottom,bodyTop:b.top}}""");print(mode,dims,flush=True);assert dims['titleBottom']<=dims['bodyTop']+1
 page.locator('.k540-document-menu>summary').click();page.locator('.k281-document-options>summary').click();assert page.locator('.k285-document-body').is_visible();page.locator('.k540-document-menu>summary').click();page.locator('.k533-tab[data-id=study]').click();assert page.locator('[data-k281-action=vivum380]').is_visible();assert page.locator('[data-k281-action=tutor400]').is_visible()
 print('errors',errors,flush=True);assert not errors
 b.close()
