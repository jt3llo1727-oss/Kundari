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
 page.wait_for_selector('.k372-stage',timeout=8000);page.wait_for_selector('.k372-art canvas[data-frame]',timeout=8000)
 page.get_by_role('button',name='Jardín zen',exact=False).first.click();assert page.locator('.k372-stage').get_attribute('data-room')=='zen'
 page.get_by_role('button',name='Dorado',exact=True).click();assert page.evaluate("__state().profile.petWorld372.Cerbero.color")=='gold'
 page.get_by_role('button',name='Medallón solar',exact=False).first.click();assert page.locator('.k372-badge').is_visible();assert page.locator('#kiremi-companion .k372-floating-badge').get_attribute('hidden') is None
 page.locator('.k372-prop-toy').click();page.wait_for_timeout(1300);x=page.locator('.k372-animal').evaluate("e=>parseFloat(e.style.left)");assert x>55;print('Habitat movement',x,flush=True)
 page.get_by_role('button',name='Descansar',exact=True).first.click();page.wait_for_timeout(750);assert page.locator('.k372-animal').get_attribute('data-pose')=='sleep'
 page.wait_for_timeout(5000);page.screenshot(path=str(output/'Kundari-v0.37.2-Habitat.png'),timeout=10000)
 page.evaluate("()=>{__state().profile.pet='Hurón';__render();}");assert page.locator('.k372-stage').get_attribute('data-room')!='zen';page.get_by_role('button',name='Bosque encantado',exact=False).first.click();page.evaluate("()=>{__state().profile.pet='Cerbero';__render();}");assert page.locator('.k372-stage').get_attribute('data-room')=='zen';assert page.locator('.k372-badge').is_visible()
 page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(250);page.screenshot(path=str(output/'Kundari-v0.37.2-Movil.png'),timeout=10000);print('errors',errors,flush=True);assert not errors;b.close()
