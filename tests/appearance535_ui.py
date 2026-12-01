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
 page.wait_for_selector('.k534-entry-swatch',timeout=8000);assert page.locator('.k534-entry-swatch').count()==16
 page.locator('#ki-id').fill('correo@example.com');page.locator('.k534-entry-swatch[data-id=coral]').click();assert page.locator('#ki-id').input_value()=='correo@example.com';assert page.locator('.ki-brand').evaluate('e=>getComputedStyle(e).backgroundColor')=='rgb(220, 121, 110)';assert page.evaluate('__saved.profile.theme')=='coral';assert page.locator('.ki-brand h1').evaluate('e=>getComputedStyle(e).color')==page.locator('.ki-brand').evaluate('e=>getComputedStyle(e).color');assert page.locator('[data-social534]').count()==2;assert page.locator('[data-social534=google]').is_disabled();page.screenshot(path='/mnt/data/Kundari-v0.53.5-Acceso.png')
 page.locator('[data-action=identity-local]').click();page.locator('[data-action=onboard-finish]').click();page.wait_for_selector('.topbar');
 for width,height in [(1440,1000),(390,844)]:
  page.set_viewport_size({'width':width,'height':height})
  for mode in ['light','dark']:
   for key in ['burgundy','dark','sage','lavender','ocean','rose','sepia','slate','graphite','terracotta','amber','turquoise','cobalt','plum','coral','jade']:
    page.evaluate('([mode,key])=>{__state().profile.appearanceMode530=mode;__state().profile.theme=key;__render()}',[mode,key]);result=page.evaluate("""()=>{const s=e=>getComputedStyle(document.querySelector(e));return [s('.topbar').backgroundColor,s('.sidebar').backgroundColor,s('.main').backgroundColor,s('.topbar').color,s('.topbar .crumb').color,s('.topbar button.primary').backgroundColor,s('.topbar button.primary').color]}""");assert result[0]==result[1] and result[0]!=result[2] and result[3]==result[4] and result[5]==('rgb(255, 255, 255)' if mode=='light' else 'rgb(37, 38, 42)') and result[6]==('rgb(37, 39, 44)' if mode=='light' else 'rgb(245, 245, 247)'),(mode,key,result)
  print('32 theme/mode combinations at',width,flush=True)
 page.set_viewport_size({'width':1440,'height':1000});page.evaluate("__state().profile.appearanceMode530='light';__state().profile.theme='amber';__render()");page.screenshot(path='/mnt/data/Kundari-v0.53.5-Interfaz.png');
 page.evaluate("__act('new-note')");page.wait_for_selector('#editor');page.locator('#note-title').fill('Fisiología cardíaca');page.locator('#editor').fill('El corazón bombea sangre. El gasto cardíaco depende de la frecuencia cardíaca.');page.locator('.k533-tabs [data-id=start]').click()
 for width in [1440,1024,768,390]:
  page.set_viewport_size({'width':width,'height':1000});page.wait_for_timeout(120)
  result=page.locator('.k281-ribbon').evaluate("e=>({width:e.clientWidth,scroll:e.scrollWidth,justify:getComputedStyle(e).justifyContent,groups:[...e.querySelectorAll('.k281-group')].map(g=>({x:g.offsetLeft,w:g.offsetWidth,top:g.offsetTop}))})")
  print('Toolbar',width,result,flush=True)
  if width>760: assert result['justify']=='space-between' and result['scroll']<=result['width']+2,result
  else: assert result['justify']=='flex-start' and result['scroll']>=result['width'],result
  if width==1440: page.screenshot(path='/mnt/data/Kundari-v0.53.5-Editor.png')
  for tab in ['insert','design','draw','study','start']:
   page.locator(f'.k533-tabs [data-id={tab}]').click();assert page.locator('.writing-workspace').get_attribute('data-k533-tab')==tab
 assert not errors,errors
 b.close()
