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
 page.evaluate("""()=>{__state().profile.tour537.active=false;__state().profile.pet='Hurón';__state().profile.petName='Kiremi';__render();localStorage.setItem('kundari.kairumi.personal.v1',JSON.stringify({version:1,settings:{memory:'off',tone:'adaptable'},chats:[{id:'chat1',title:'Repaso de fisiología',updated:Date.now(),messages:[{role:'user',content:'¿Cómo estudio este tema?'},{role:'assistant',content:'Organiza tu estudio en conceptos, ejemplos y preguntas de repaso.'}]},{id:'chat2',title:'Plan semanal',updated:Date.now(),messages:[{role:'user',content:'Organiza la semana'}]}],memories:[]}));__go('kairumi')}""")
 page.wait_for_selector('.k5715-engine-button');page.wait_for_timeout(300)
 assert page.locator('.k5715-engine-button').inner_text()=='Sin conexión'
 page.locator('#kpi-input').fill('Borrador de prueba');page.evaluate("window.__chatNode=document.querySelector('#k216-chat-root');__go('home');__go('kairumi')");assert page.locator('#kpi-input').input_value()=='Borrador de prueba';assert page.evaluate("window.__chatNode===document.querySelector('#k216-chat-root')")
 for w in (320,390,760,1024,1440):
  page.set_viewport_size({'width':w,'height':900});page.wait_for_timeout(150)
  page.locator('[data-kp=history-toggle]:visible').first.click();assert page.locator('#k24-history').is_visible();assert page.locator('#k24-history').evaluate('(e)=>document.activeElement===e')
  page.locator('#k24-history').fill('Plan semanal');assert page.locator('.kpi-history-row:visible').count()==1;page.locator('[data-kp=select][data-id=chat2]').click();assert page.get_by_text('Organiza la semana',exact=True).is_visible()
  if page.locator('#k24-history').is_visible():page.locator('.k5715-history-head button').click()
  assert not page.locator('[data-kp=rename]').is_visible();assert not page.locator('[data-kp=attach-document]').is_visible()
  page.locator('[data-kp=options-toggle]').click();assert page.locator('[data-kp=rename]').is_visible();assert page.locator('[data-kp=export-current5715]').is_visible();page.locator('[data-kp=options-toggle]').click()
  page.locator('[data-kp=compose-options]').click();assert page.locator('[data-kp=attach-document]').is_visible();assert page.locator('[data-kp=web-toggle]').is_visible();assert page.locator('#k549-voice').is_visible();page.locator('[data-kp=compose-options]').click()
  page.locator('#kpi-input').fill('Texto breve');height=page.locator('#kpi-input').evaluate('(e)=>e.clientHeight');page.locator('#kpi-input').fill('Uno\nDos\nTres\nCuatro');assert page.locator('#kpi-input').evaluate('(e)=>e.clientHeight')>height;assert 'Soles' in page.locator('[data-soles575]').inner_text();page.locator('#kpi-input').fill('')
  page.locator('.k5715r-cost > summary').click();assert page.locator('[data-soles-parts575]').is_visible();page.locator('.k5715r-cost > summary').click()
  if w in (390,1440):page.screenshot(path=str(output/f'Kundari-05715-rev2-chat-{w}.png'))
  print('chat viewport',w,'OK',flush=True)
 page.locator('.k5715-engine-button').click();assert page.get_by_role('heading',name='Diagnóstico y disponibilidad',exact=True).is_visible();assert not errors,errors
 b.close()
