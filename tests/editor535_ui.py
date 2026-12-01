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



 page.evaluate("__act('new-note')");page.wait_for_selector('#editor');page.locator('#note-title').fill('Fisiología cardíaca');page.locator('#editor').fill('El corazón bombea sangre. El gasto cardíaco depende de la frecuencia cardíaca.');page.keyboard.press('Home')
 def select_words(start,end):
  page.evaluate('''([start,end])=>{const e=document.querySelector('#editor');e.focus();const walker=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let n,total=0,first=null,last=null,fo=0,lo=0;while(n=walker.nextNode()){if(!first&&start<total+n.length){first=n;fo=start-total;}if(end<=total+n.length){last=n;lo=end-total;break;}total+=n.length;}const r=document.createRange();r.setStart(first,fo);r.setEnd(last,lo);getSelection().removeAllRanges();getSelection().addRange(r);}''',[start,end]);page.wait_for_selector('#k216-selection-menu:not([hidden])')
 page.locator('.k533-tabs [data-id=start]').click();select_words(0,10)
 page.locator('.k281-compact [data-action=k533-color-palette][data-id=highlight]').click();page.locator('[data-k533-swatch="#f5b9d3"]').click();page.locator('#dialog-form button[type=submit]').click();page.wait_for_function('!document.querySelector("dialog").open');assert page.evaluate('__state().profile.highlight338.color')=='#f5b9d3';assert 'background-color' in page.locator('#editor').inner_html(),page.locator('#editor').inner_html()
 select_words(11,24);page.locator('#k216-selection-menu [data-action=k533-color-apply][data-id=highlight]').click();assert page.locator('#editor').inner_html().count('background-color')>=2,page.locator('#editor').inner_html()
 select_words(25,40);page.locator('#k216-selection-menu [data-cmd=bold]').click();assert '<b>' in page.locator('#editor').inner_html() or '<strong>' in page.locator('#editor').inner_html(),page.locator('#editor').inner_html()
 page.screenshot(path='/mnt/data/Kundari-v0.53.5-Seleccion.png');select_words(25,40);page.locator('#k216-selection-menu [data-id=more]').click();assert 'Investigar en internet' in page.locator('dialog').inner_text();page.locator('dialog [data-id=explain]').click();page.wait_for_selector('#k216-context-mode',state='attached');assert page.locator('#k216-context-mode').input_value()=='selection';page.evaluate("__act('k216-toggle')");print('Formato y marcador compartido: PASS',flush=True)
 for tab in ['insert','design','draw','study','start']:
  page.locator(f'.k533-tabs [data-id={tab}]').click();assert page.locator('.writing-workspace').get_attribute('data-k533-tab')==tab;assert page.locator('.k281-ribbon').is_visible()==(tab=='start'),tab
 page.locator('.k533-extra').click();assert page.locator('.writing-workspace').get_attribute('data-k281-full')=='true';page.locator('.k533-extra').click();print('Pestañas y herramientas completas: PASS',flush=True)
 page.locator('.k532-design-strip [data-action=k315-background]').click();assert page.locator('#k315-bg-file').count()==1;page.keyboard.press('Escape');page.set_viewport_size({'width':390,'height':844});select_words(25,40);rect=page.locator('#k216-selection-menu').bounding_box();assert rect['x']>=0 and rect['x']+rect['width']<=391,rect;page.screenshot(path='/mnt/data/Kundari-v0.53.5-Seleccion-movil.png');print('Fondo conservado y menú en pantalla móvil: PASS',flush=True)
 assert not errors,errors;b.close()
