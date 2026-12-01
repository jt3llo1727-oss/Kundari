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

 page.evaluate("""()=>{Object.assign(__state().profile,{navPosition336:'bottom',dockStyle363:'continuous',sidebarCollapsed:false,sidebarMode:'full',pet:'Hurón',petArt347:'redesign',petMotion:'walk',petPlace:'Libre',petEnergy:'Juguetón',petFocus:false,petJump:false,petClimb:false});__render();}""")
 page.wait_for_selector('#kiremi-companion canvas[data-frame]',timeout=15000)
 def verify_nav():
  page.wait_for_timeout(200)
  vals=page.evaluate("""()=>{const s=document.querySelector('.sidebar').getBoundingClientRect(),l=document.querySelector('#k216-launcher').getBoundingClientRect(),buttons=[...document.querySelectorAll('.k361-dock button')].map(b=>b.getBoundingClientRect());return {count:buttons.length,bar:[s.left,s.top,s.right,s.bottom],launcher:[l.left,l.top,l.right,l.bottom],fit:buttons.every(b=>b.width>0&&b.left>=-1&&b.right<=innerWidth+1&&b.bottom<=innerHeight+1&&b.top>=s.top-1),overflow:document.documentElement.scrollWidth>innerWidth+2,overlap:l.bottom>s.top};}""")
  print('NAV',vals,flush=True);assert vals['count']==17 and vals['fit'] and not vals['overflow'],vals
 verify_nav()
 page.locator('#toast').evaluate('e=>e.style.display="none"')
 page.screenshot(path=str(output/'Kundari-v0.37.0-Barra.png'))
 for pet in ['Hurón','Mapache','Camaleón','Dinosaurio','Cerbero']:
  page.evaluate("pet=>{__state().profile.pet=pet;__render();}",pet);page.wait_for_selector('#kiremi-companion canvas[data-frame]',timeout=10000)
  samples=[]
  for _ in range(12):
   page.wait_for_timeout(110);samples.append(page.evaluate("()=>{const r=document.querySelector('#kiremi-companion'),c=r.querySelector('canvas');return {x:parseFloat(r.style.left),y:parseFloat(r.style.top),pose:c.dataset.pose,frame:c.dataset.frame,visible:getComputedStyle(r).visibility,mood:r.dataset.mood}}"))
  print(pet,samples,flush=True);assert max(x['x'] for x in samples)-min(x['x'] for x in samples)>3 or max(x['y'] for x in samples)-min(x['y'] for x in samples)>3;assert len(set(x['frame'] for x in samples if x['pose']=='walk'))>=2;assert all(x['visible']=='visible' for x in samples)
  if pet=='Hurón':page.screenshot(path=str(output/'Kundari-v0.37.0-Kiremi.png'))
 page.set_viewport_size({'width':390,'height':844});verify_nav();assert not page.locator('.k336-nav-menu').evaluate('e=>e.open');page.screenshot(path=str(output/'Kundari-v0.37.0-Movil.png'))
 page.evaluate("()=>{__state().profile.dockStyle363='floating';__render();}");page.wait_for_timeout(200);print('floating',page.locator('.k361-dock').is_visible(),flush=True);assert page.locator('.k361-dock').is_visible();page.set_viewport_size({'width':1440,'height':1050});page.wait_for_timeout(200);verify_nav();page.screenshot(path=str(output/'Kundari-v0.37.0-Dock.png'));print('DOCK CORNER',page.evaluate("()=>{const l=document.querySelector('#k216-launcher').getBoundingClientRect(),s=document.querySelector('.sidebar').getBoundingClientRect();return {bottom:innerHeight-l.bottom,right:innerWidth-l.right,overlap:l.left<s.right&&l.right>s.left&&l.bottom>s.top&&l.top<s.bottom}}"),flush=True)
 page.evaluate("()=>{__state().profile.pet='Cerbero';__state().profile.petArt347='redesign';__render();}");page.evaluate("()=>__act('go','pet')");page.wait_for_selector('.k370-personality',timeout=5000)
 page.locator('[data-action=k351-action][data-id=sleep]').click();page.wait_for_selector('.k351-preview[data-frame]',timeout=8000);page.wait_for_timeout(2600);print('CERBERO SLEEP',page.locator('.k351-preview').get_attribute('data-frame'),flush=True);assert page.locator('.k351-preview').get_attribute('data-frame')=='12';page.locator('[data-profile=petTalk370]').select_option('Reservado');assert page.evaluate("__state().profile.petTalk370")=='Reservado';page.screenshot(path=str(output/'Kundari-v0.37.0-Identidad.png'));print('errors',errors,flush=True);assert not errors; b.close()
