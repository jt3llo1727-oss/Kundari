from playwright.sync_api import sync_playwright
from pathlib import Path
import re,base64,json
assets={}
root=Path(__file__).resolve().parents[1]/'public'
output=Path(__import__('os').environ.get('KUNDARI_TEST_OUTPUT','artifacts/home9962'));output.mkdir(parents=True,exist_ok=True)
sources={p.name:p.read_text() for p in root.glob('*.js') if p.name!='sw.js'}
sources['storage.js']='export const load=async()=>window.__saved,save=async x=>{window.__saved=structuredClone(x)},putBlob=async(id,b)=>{(window.__blobs??=new Map()).set(id,b)},getBlob=async id=>window.__blobs?.get(id)||null,delBlob=async id=>window.__blobs?.delete(id),replaceAll=save,saveWithDeletedBlobs=async(x,ids)=>{if(window.__failDelete)throw Error("Fallo simulado");window.__saved=structuredClone(x);for(const id of ids)window.__blobs?.delete(id)};'
# inline app logo and pet assets referenced directly, preserve source behavior otherwise
for file in ['assets/icon-192.png','assets/icon.svg','assets/logo-referencia.png','assets/kairumi-sun.svg','assets/kundari-mark.svg']:
 data='data:'+('image/svg+xml' if file.endswith('.svg') else 'image/png')+';base64,'+base64.b64encode((root/file).read_bytes()).decode()
 sources['app.js']=sources['app.js'].replace(file,data)
sources['app.js']=sources['app.js'].replace('const view=sessionView574(info,currentScope569());if(view===','const view=window.__accountMock&&!window.__founderMock?\'match\':sessionView574(info,currentScope569());if(view===')
sources['app.js']+='\nwindow.__newNote=newNote;window.__sanitize26=sanitize;window.__prepare26=prepareRich;window.__import26=richImport9926;window.__block26=blockHtml;window.__commit26=commitEditor;window.__openNote=openNote;window.__titleStyle=titleStyle540;window.__setAppearance23=(mode)=>{state.profile.appearanceMode530=mode;applyCustomTheme()};window.__folderDialog=folderDialog;window.__notebookCoverDialog=notebookCoverDialog;window.__notebookCreate=notebookCreate;window.__openNotebook=openNotebook;window.__bookCover=bookCover;window.__subjectTile=subjectTile;window.__go=go;window.__act=action;window.__state=()=>state;window.__render=render;window.__persist=persist;window.__form=formDialog;window.__health=healthDialog;window.__account=accountDialog;window.__ownerSetup=founderSetup997;window.__premium= premiumDialog999;window.__setFree=()=>{const email="demo@example.test";setScope569(accountScope569({email}));sessionInfo574={account:{email},access:{role:"free",active:false}};};window.__setFounder=()=>{const email="demo@example.test";setScope569(accountScope569({email}));sessionInfo574={account:{email},role:"founder",founderEligible:true,accountLabel:"kundari.ceo",passwordAccount:true};};'
sources['app.js']=sources['app.js'].replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
assets={str(f.relative_to(root)):'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/mascotas').glob('polish-*.png'))+list((root/'assets/mascotas').glob('identity370-*.png'))+[root/'assets/mascotas/cerbero-marcha.png',root/'assets/mascotas/camaleon-marcha.png']}
welcome={f.name:base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/welcome362').iterdir())+list((root/'assets/class510').iterdir())}
# Create actual ESM modules in dependency order using blob URLs. No server/navigation needed.
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=__import__('os').environ.get('KUNDARI_CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process']);page=b.new_page(viewport={'width':1440,'height':900});page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content('<link rel="icon" href="data:,"/><style>'+ (root/'styles.css').read_text().replace('assets/kundari-official-mask544.png','data:image/png;base64,'+base64.b64encode((root/'assets/kundari-official-mask544.png').read_bytes()).decode()).replace('assets/composition-seamless.png','data:image/png;base64,'+base64.b64encode((root/'assets/composition-seamless.png').read_bytes()).decode())+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>');page.evaluate('''async ({sources,assets,welcome})=>{const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){prop.set.call(this,assets[v]||v)}});const map=new Map();window.__saved=undefined;const ls=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>ls.get(k)??null,setItem:(k,v)=>ls.set(k,v),removeItem:k=>ls.delete(k)}});new MutationObserver(()=>{for(const i of document.images){const a=i.getAttribute('src');if(assets[a])i.src=assets[a];}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});window.fetch=async (u,opts)=>{if(window.__accountMock&&String(u).includes('/api/account/')){let d={};if(String(u).endsWith('/status'))d={account:{email:'demo@example.test'},mode:'local',providers:{},...(window.__founderMock?{role:'founder',founderEligible:true,accountLabel:'kundari.ceo',passwordAccount:true,financeAdmin950:true}:{})};else if(String(u).endsWith('/snapshot/meta'))d={revision:null,updated:null};else if(String(u).endsWith('/snapshot/history'))d={revisions:[]};return Response.json(d)}if(String(u).includes('/api/region910/rates'))return Response.json({source:'ECB',date:new Date().toISOString().slice(0,10),rates:{EUR:1,MXN:20,USD:1.1}});if(String(u).includes('/api/kairumi/generate'))return new Response(JSON.stringify({text:'Revisión simulada: compara las cavidades con el fragmento.'}));const a=welcome[String(u).split('/').pop()];return a?new Response(Uint8Array.from(atob(a),c=>c.charCodeAt(0))):new Response('{}',{status:404})};function url(n){if(map.has(n))return map.get(n);let s=sources[n];if(!s)throw Error(n);s=s.replace(/(from\\s*['"]|import\\s*['"])(\\.\\/[^'"]+)(['"])/g,(_,a,b,c)=>a+url(b.slice(2))+c);const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));map.set(n,u);return u;}await import(url('app.js'));}''',{'sources':sources,'assets':assets,'welcome':welcome})


 page.wait_for_selector('#k900-first form',timeout=12000);page.locator('#k900-first button').click();page.wait_for_selector('.ki-entry-card');page.locator('[data-action=identity-local]').click();page.locator('[data-action=onboard-finish]').click();page.wait_for_selector('.k62-home');page.evaluate("if(__state().profile.tour537)__state().profile.tour537.active=false;__state().profile.pet='Sin mascota';__render()")
 page.evaluate('''()=>{const s=__state(),now=new Date(),d=now.getFullYear()+'-'+String(now.getMonth()+1).padStart(2,'0')+'-'+String(now.getDate()).padStart(2,'0');s.tasks=[{id:'test-task',title:'Repasar apuntes',kind:'task',date:d,time:'10:30',done:false}];s.routines27={items:[{id:'r1',title:'Leer 20 minutos',time:'08:00',days:[0,1,2,3,4,5,6]},{id:'r2',title:'Organizar apuntes',days:[0,1,2,3,4,5,6]},{id:'r3',title:'Preparar clase',days:[0,1,2,3,4,5,6]}],done:{}};__render()}''')
 assert page.locator('.k359-grid>.k359-day').count()==1
 assert page.locator('.k359-grid>.k359-routines').count()==1
 assert page.locator('.topbar,.mobilebar').count()==0
 print('initial render OK',flush=True)
 # Inline search: preserves categories, keyboard, and agenda navigation.
 page.locator('#k16-global-query').click()
 page.locator('#k16-global-query').fill('Repasar')
 assert page.locator('.k63-search-panel').is_visible()
 assert not page.locator('#modal').evaluate('e=>e.open')
 assert page.locator('.k63-result-group h3').inner_text()=='Agenda'
 assert page.locator('.k335-result').count()==1
 assert page.locator('.k62-favorites').is_visible()
 page.locator('[data-search335=note]').click()
 assert 'No hay coincidencias' in page.locator('#k16-global-results').inner_text()
 page.locator('[data-search335=all]').click()
 page.locator('#k16-global-query').press('Escape')
 assert not page.locator('.k63-search-panel').is_visible()
 page.locator('#k16-global-query').fill('Repasar')
 page.locator('#k16-global-query').press('Enter')
 assert page.locator('body').get_attribute('data-view')=='agenda'
 assert not page.locator('#modal').evaluate('e=>e.open')
 page.keyboard.press('Control+k')
 assert page.locator('.k63-search-panel').is_visible()
 assert page.locator('body').get_attribute('data-view')=='home'
 page.locator('.k63-clear').click()
 print('inline search OK',flush=True)

 page.get_by_role('checkbox',name='Leer 20 minutos').click();assert page.get_by_role('checkbox',name='Leer 20 minutos').get_attribute('aria-checked')=='true'
 page.locator('.k62-week button').first.click();assert page.locator('.k62-week button').first.get_attribute('aria-pressed')=='true'
 page.locator('[data-action=k62-favorites-edit]').click();page.locator('[data-fav-id=focus]').click();page.locator('#dialog-form button[type=submit]').click();assert page.locator('.k62-favorite[data-id=focus]').count()==1
 page.locator('[data-action=k27-home-settings]').click();assert page.locator('.k359-catalog-card').count()==19
 page.locator('[data-studio-toggle=calendar]').click();page.locator('[data-studio-size=large][data-key=calendar]').click();page.locator('.k359-studio-actions button[type=submit]').click();assert page.locator('.k62-grid>.k359-calendar.k359-size-large').count()==1
 page.locator('[data-action=k27-home-settings]').click();page.locator('[data-studio-reset]').click();page.locator('.k359-studio-actions button[type=submit]').click()
 page.evaluate("delete __state().profile.homeFavorites9962;__render()")
 page.evaluate("__act('k62-day',__state().tasks[0].date)")
 for theme in ['burgundy','sage','lavender','dark']:
  page.evaluate("(theme)=>{__state().profile.theme=theme;__state().profile.appearanceMode530=theme==='dark'?'dark':'light';__render()}",theme)
  for width,height in [(1440,900),(1024,768),(834,1194),(390,844),(320,640)]:
   page.set_viewport_size({'width':width,'height':height});page.wait_for_timeout(130)
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),(theme,width,page.evaluate('document.documentElement.scrollWidth'))
   assert page.locator('.k62-home-header').is_visible()
   if width<=1100:
    dock=page.locator('.bottom-nav');assert dock.is_visible(),(theme,width)
    assert dock.locator('button').count()==5
    assert dock.locator('button').nth(2).get_attribute('data-action')=='k216-toggle'
    assert not page.locator('#k216-launcher').is_visible()
    assert not page.locator('.sidebar').is_visible()
    rect=dock.bounding_box();assert rect['x']>=0 and rect['x']+rect['width']<=width+1,(width,rect)
   else:
    assert page.locator('.sidebar').is_visible(),(theme,width)
    assert page.locator('#k216-launcher').is_visible(),(theme,width)
    assert not page.locator('.k62-sidebar-sun,.sidebar .k16-global').count()
   if theme in ['burgundy','dark'] and width in [1440,390]:
    page.locator('#k16-global-query').fill('Repasar')
    assert page.locator('.k63-search-panel').is_visible()
    assert not page.locator('#modal').evaluate('e=>e.open')
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
    page.screenshot(path=str(output/f'buscar-{theme}-{width}.png'),full_page=False)
    page.locator('.k63-clear').click()
   if theme in ['burgundy','dark','sage'] and width in [1440,1024,834,390]:page.screenshot(path=str(output/f'{theme}-{width}.png'),full_page=False)
   print(theme,width,'OK',flush=True)
 page.set_viewport_size({'width':1440,'height':900});page.evaluate("const s=__state();s.profile.theme='burgundy';s.profile.appearanceMode530='light';s.profile.ambient5711={kind:'aurora'};__render()")
 print('ambient',page.locator('body').get_attribute('data-home-ambient'),flush=True)
 if page.locator('body[data-home-ambient]').count():
  assert page.locator('.k62-home-header').evaluate("e=>getComputedStyle(e,'::before').display")=='none'
  page.screenshot(path=str(output/'fondo-personalizado.png'),full_page=True)
 for view in ['spaces','audio','study','agenda','workspace','settings','help','focus','learning','market','home']:
  page.evaluate('v=>__go(v)',view);page.wait_for_timeout(80)
  assert page.locator('.topbar,.mobilebar').count()==0,view
  assert page.locator('.k62-notice').is_visible(),view
 print('global views OK',flush=True)
 page.evaluate("__newNote()");page.wait_for_selector('#editor');assert page.locator('.k540-route').is_visible();assert page.locator('.k9930-share').is_visible()
 print('editor OK',flush=True)
 assert not errors,errors
 print('PASS',flush=True)
 b.close()
