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
 page.evaluate("__state().profile.tour537.active=false;__state().profile.pet='Sin mascota';__state().profile.editorToolLayout='top';__state().profile.editorFocus=false;__render()")
 page.evaluate("__act('new-note','')");title=page.locator('#note-title');title.fill('Prueba cursor 577');title.press('Enter');page.wait_for_timeout(200)
 assert page.evaluate("document.activeElement.id==='editor' && getSelection().isCollapsed && document.querySelector('#editor').contains(getSelection().anchorNode)"),page.evaluate("[document.activeElement.id,getSelection().anchorNode?.nodeName]")
 page.keyboard.type('Texto escrito sin clic');assert 'Texto escrito sin clic' in page.locator('#editor').inner_text();assert title.input_value()=='Prueba cursor 577'
 for w in (320,390,760,1024,1440):
  page.set_viewport_size({'width':w,'height':900});page.wait_for_timeout(120)
  for tab in ('start','insert','design','draw','study'):
   page.locator(f'[data-action=k533-tab][data-id={tab}]:visible').click();page.wait_for_timeout(80)
   assert page.locator(f'[data-action=k533-tab][data-id={tab}]').get_attribute('aria-pressed')=='true'
   result=page.evaluate("""()=>{const tabs=document.querySelector('.k533-tabs'),w=document.querySelector('.writing-workspace');return {single:[...w.querySelectorAll('.k533-extra,.k281-more')].filter(e=>e.getClientRects().length).length,nowrap:getComputedStyle(tabs).flexWrap,overflow:getComputedStyle(tabs).overflowX,body:document.documentElement.scrollWidth,viewport:innerWidth}}""")
   assert result['single']==1 and result['nowrap']=='nowrap' and result['overflow']=='auto', (w,tab,result)
   if tab=='insert':
    result=page.evaluate("""()=>{const bs=[...document.querySelectorAll('.k282-insert-strip>button')].filter(e=>e.getClientRects().length);const r=bs.map(e=>e.getBoundingClientRect());return {count:bs.length,collisions:r.some((a,i)=>r.slice(i+1).some(b=>Math.min(a.right,b.right)-Math.max(a.left,b.left)>1&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>1)),min:Math.min(...r.map(a=>a.height))}}""")
    assert result['count']==13 and not result['collisions'] and (w>760 or result['min']>=44), (w,result)
  page.locator('[data-action=k533-tab][data-id=start]:visible').click();page.wait_for_timeout(100)
  if w in (390,1440):page.screenshot(path=str(output/f'Kundari-05714-editor-{w}.png'))
  print('editor viewport',w,'OK',flush=True)
 assert 'Texto escrito sin clic' in page.locator('#editor').inner_text();assert not errors,errors
 b.close()
