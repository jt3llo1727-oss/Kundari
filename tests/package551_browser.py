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
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process']);page=b.new_page(viewport={'width':1440,'height':1050});page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content('<link rel="icon" href="data:,"/><style>'+ (root/'styles.css').read_text().replace('assets/kundari-official-mask544.png','data:image/png;base64,'+base64.b64encode((root/'assets/kundari-official-mask544.png').read_bytes()).decode())+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>');page.evaluate('''async ({sources,assets,welcome})=>{const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){prop.set.call(this,assets[v]||v)}});const map=new Map();window.__saved=undefined;const ls=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>ls.get(k)??null,setItem:(k,v)=>ls.set(k,v),removeItem:k=>ls.delete(k)}});new MutationObserver(()=>{for(const i of document.images){const a=i.getAttribute('src');if(assets[a])i.src=assets[a];}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});window.fetch=async (u,opts)=>{if(String(u).includes('/api/kairumi/generate'))return new Response(JSON.stringify({text:'Revisión simulada: compara las cavidades con el fragmento.'}));const a=welcome[String(u).split('/').pop()];return a?new Response(Uint8Array.from(atob(a),c=>c.charCodeAt(0))):new Response('{}',{status:404})};function url(n){if(map.has(n))return map.get(n);let s=sources[n];if(!s)throw Error(n);s=s.replace(/(from\\s*['"]|import\\s*['"])(\\.\\/[^'"]+)(['"])/g,(_,a,b,c)=>a+url(b.slice(2))+c);const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));map.set(n,u);return u;}await import(url('app.js'));}''',{'sources':sources,'assets':assets,'welcome':welcome})
 page.wait_for_selector('.ki-entry-card',timeout=8000);page.locator('[data-action=identity-local]').click();page.locator('[data-action=onboard-finish]').click()
 page.wait_for_timeout(300);page.evaluate("__state().profile.tour537.active=false;__state().profile.pet='Sin mascota';__state().notes.push({id:'loose545',title:'Apunte sin carpeta de prueba',folder:'',html:'<p>Texto de prueba</p>',mode:'vertical',updated:Date.now()});__state().folders.push({id:'materia545',name:'Cardiología',parentId:''});__render()")
 for pos in ['bottom','left','right','top']:
  page.evaluate("(pos)=>{__state().profile.navPosition336=pos;__state().profile.dockStyle363='floating';__render()}",pos);page.wait_for_timeout(200)
  visible=page.locator('.sidebar [data-id=spaces][data-action=go]:visible,.bottom-nav [data-id=spaces][data-action=go]:visible');print(pos,visible.count(),flush=True);assert visible.count()>0
  assert page.locator('.sidebar .k27-shelf').count()==0;target=visible.last;target.hover();fly=page.locator('.k545-library-flyout');fly.wait_for(state='visible');assert 'Apunte sin carpeta de prueba' in fly.inner_text();assert 'Apuntes recientes' not in fly.inner_text();assert page.locator('.sidebar .k27-shelf').count()==0
  ar=target.bounding_box();fr=fly.bounding_box();print('geometry',pos,ar,fr,flush=True);assert fr['x']>=0 and fr['y']>=0 and fr['x']+fr['width']<=1441 and fr['y']+fr['height']<=1051
  page.wait_for_timeout(180);page.screenshot(path=f'/mnt/data/Kundari-v0.55.1-Biblioteca-{pos}.png');page.mouse.move(710,500);page.wait_for_timeout(400);assert not fly.is_visible()
 page.evaluate("__state().profile.navPosition336='left';__state().profile.sidebarMode='full';__render()")
 page.set_viewport_size({'width':1200,'height':530});page.wait_for_timeout(300)
 foot=page.locator('.sidebar-footer:visible');nav=page.locator('.sidebar>.nav:visible');print('footer',foot.count(),'nav',nav.count(),flush=True)
 if foot.count() and nav.count():
  before=foot.bounding_box();nav.evaluate('(el)=>el.scrollTop=el.scrollHeight');after=foot.bounding_box();print('fixed',before,after,flush=True);assert abs(before['y']-after['y'])<1 and after['y']+after['height']<=531
  page.screenshot(path='/mnt/data/Kundari-v0.55.1-Barra-lateral.png')
 page.set_viewport_size({'width':1440,'height':1050});page.evaluate("__go('market')")
 page.wait_for_timeout(400)
 print('market cards',page.locator('[data-mk=preview]').count(),flush=True)
 if page.locator('[data-mk=preview]').count():
  page.locator('[data-mk=preview]').first.click();page.locator('.k317-viewer[open]').wait_for();paper=page.locator('.k317-viewer .k36-paper');print('preview',paper.count(),flush=True)
  if paper.count():
   print('paper',paper.first.bounding_box(),flush=True);assert page.locator('[data-mk=zoom317][data-key=width]').get_attribute('aria-pressed')=='true';page.screenshot(path='/mnt/data/Kundari-v0.55.1-Plantilla.png')
 print('errors',errors,flush=True);assert not errors;b.close()
