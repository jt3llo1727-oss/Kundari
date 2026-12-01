from playwright.sync_api import sync_playwright
from pathlib import Path
import re,base64,json
assets={}
root=Path(__file__).resolve().parents[1]/'public'
output=Path('/mnt/data');output.mkdir(exist_ok=True)
sources={p.name:p.read_text() for p in root.glob('*.js') if p.name!='sw.js'}
sources['storage.js']='export const load=async()=>window.__saved,save=async x=>{window.__saved=structuredClone(x)},putBlob=async()=>{},getBlob=async()=>null,delBlob=async()=>{},replaceAll=save;'
# inline app logo and pet assets referenced directly, preserve source behavior otherwise
for file in ['assets/icon-192.png','assets/logo-referencia.png','assets/kairumi-sun.svg','assets/kundari-mark.svg']:
 data='data:'+('image/svg+xml' if file.endswith('.svg') else 'image/png')+';base64,'+base64.b64encode((root/file).read_bytes()).decode()
 sources['app.js']=sources['app.js'].replace(file,data)
sources['app.js']+='\nwindow.__act=action;window.__state=()=>state;window.__render=render;'
sources['app.js']=sources['app.js'].replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
assets={str(f.relative_to(root)):'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/mascotas').glob('polish-*.png'))+list((root/'assets/mascotas').glob('identity370-*.png'))+[root/'assets/mascotas/cerbero-marcha.png']}
# Create actual ESM modules in dependency order using blob URLs. No server/navigation needed.
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process']);page=b.new_page(viewport={'width':1440,'height':1050});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content('<style>'+ (root/'styles.css').read_text()+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>');page.evaluate('''async ({sources,assets})=>{const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){prop.set.call(this,assets[v]||v)}});const map=new Map();window.__saved=null;const ls=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>ls.get(k)??null,setItem:(k,v)=>ls.set(k,v),removeItem:k=>ls.delete(k)}});new MutationObserver(()=>{for(const i of document.images){const a=i.getAttribute('src');if(assets[a])i.src=assets[a];}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});window.fetch=async()=>new Response('{}',{status:404});function url(n){if(map.has(n))return map.get(n);let s=sources[n];if(!s)throw Error(n);s=s.replace(/(from\\s*['"]|import\\s*['"])(\\.\\/[^'"]+)(['"])/g,(_,a,b,c)=>a+url(b.slice(2))+c);const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));map.set(n,u);return u;}await import(url('app.js'));}''',{'sources':sources,'assets':assets})
 page.wait_for_selector('[data-action=identity-local]',timeout=8000);page.locator('[data-action=identity-local]').click();
 for i in range(3):page.locator('[data-action=onboard-next]').click()
 page.locator('[data-action=onboard-enter]').click();page.wait_for_selector('.k359-progress',timeout=8000)

 page.evaluate("()=>{Object.assign(__state().profile,{pet:'Cerbero',petArt347:'redesign',petMotion:'fixed'});__render();return __act('go','pet');}")
 page.wait_for_selector('.k370-personality',timeout=8000);page.locator('[data-action=k351-action][data-id=sleep]').click(timeout=8000);page.wait_for_selector('.k351-preview[data-frame]',timeout=8000);page.wait_for_timeout(2600);print('CERBERO SLEEP',page.locator('.k351-preview').get_attribute('data-frame'),flush=True);assert page.locator('.k351-preview').get_attribute('data-frame')=='12';page.locator('[data-profile=petTalk370]').select_option('Reservado',timeout=8000);assert page.evaluate("__state().profile.petTalk370")=='Reservado';page.screenshot(path=str(output/'Kundari-v0.37.0-Identidad.png'),full_page=True,timeout=8000);print('errors',errors,flush=True);assert not errors; b.close()
