from playwright.sync_api import sync_playwright, expect
from pathlib import Path
import re,base64,json
assets={}
root=Path(__file__).resolve().parents[1]/'public'
output=Path(__import__('os').environ.get('KUNDARI_TEST_OUTPUT','artifacts/appearance9952'));output.mkdir(parents=True,exist_ok=True)
sources={p.name:p.read_text() for p in root.glob('*.js') if p.name!='sw.js'}
sources['storage.js']='export const load=async()=>window.__saved,save=async x=>{window.__saved=structuredClone(x)},putBlob=async(id,b)=>{(window.__blobs??=new Map()).set(id,b)},getBlob=async id=>window.__blobs?.get(id)||null,delBlob=async id=>window.__blobs?.delete(id),replaceAll=save,saveWithDeletedBlobs=async(x,ids)=>{if(window.__failDelete)throw Error("Fallo simulado");window.__saved=structuredClone(x);for(const id of ids)window.__blobs?.delete(id)};'
# inline app logo and pet assets referenced directly, preserve source behavior otherwise
for file in ['assets/icon-192.png','assets/icon.svg','assets/logo-referencia.png','assets/kairumi-sun.svg','assets/kundari-mark.svg']:
 data='data:'+('image/svg+xml' if file.endswith('.svg') else 'image/png')+';base64,'+base64.b64encode((root/file).read_bytes()).decode()
 sources['app.js']=sources['app.js'].replace(file,data)
sources['app.js']=sources['app.js'].replace('const view=sessionView574(info,currentScope569());if(view===','const view=window.__accountMock&&!window.__founderMock?\'match\':sessionView574(info,currentScope569());if(view===')
sources['app.js']+='\nwindow.__newNote=newNote;window.__sanitize26=sanitize;window.__prepare26=prepareRich;window.__import26=richImport9926;window.__block26=blockHtml;window.__commit26=commitEditor;window.__openNote=openNote;window.__titleStyle=titleStyle540;window.__setAppearance23=(mode)=>{state.profile.appearanceMode530=mode;applyCustomTheme()};window.__folderDialog=folderDialog;window.__notebookCoverDialog=notebookCoverDialog;window.__notebookCreate=notebookCreate;window.__openNotebook=openNotebook;window.__bookCover=bookCover;window.__subjectTile=subjectTile;window.__go=go;window.__flexSetView=flexSetView;window.__act=action;window.__state=()=>state;window.__render=render;window.__persist=persist;window.__form=formDialog;window.__health=healthDialog;window.__account=accountDialog;window.__ownerSetup=founderSetup997;window.__premium= premiumDialog999;window.__setFree=()=>{const email="demo@example.test";setScope569(accountScope569({email}));sessionInfo574={account:{email},access:{role:"free",active:false}};};window.__setFounder=()=>{const email="demo@example.test";setScope569(accountScope569({email}));sessionInfo574={account:{email},role:"founder",founderEligible:true,accountLabel:"kundari.ceo",passwordAccount:true};};'
sources['app.js']=sources['app.js'].replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
assets={str(f.relative_to(root)):'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/mascotas').glob('polish-*.png'))+list((root/'assets/mascotas').glob('identity370-*.png'))+[root/'assets/mascotas/cerbero-marcha.png',root/'assets/mascotas/camaleon-marcha.png']}
welcome={f.name:base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/welcome362').iterdir())+list((root/'assets/class510').iterdir())}
# Create actual ESM modules in dependency order using blob URLs. No server/navigation needed.
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=__import__('os').environ.get('KUNDARI_CHROMIUM') or p.chromium.executable_path,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process']);page=b.new_page(viewport={'width':1440,'height':900});page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content('<link rel="icon" href="data:,"/><style>'+ (root/'styles.css').read_text().replace('assets/kundari-official-mask544.png','data:image/png;base64,'+base64.b64encode((root/'assets/kundari-official-mask544.png').read_bytes()).decode()).replace('assets/composition-seamless.png','data:image/png;base64,'+base64.b64encode((root/'assets/composition-seamless.png').read_bytes()).decode())+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>');page.evaluate('''async ({sources,assets,welcome})=>{const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){prop.set.call(this,assets[v]||v)}});const map=new Map();window.__saved=undefined;const ls=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>ls.get(k)??null,setItem:(k,v)=>ls.set(k,v),removeItem:k=>ls.delete(k)}});new MutationObserver(()=>{for(const i of document.images){const a=i.getAttribute('src');if(assets[a])i.src=assets[a];}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});window.fetch=async (u,opts)=>{if(window.__accountMock&&String(u).includes('/api/account/')){let d={};if(String(u).endsWith('/status'))d={account:{email:'demo@example.test'},mode:'local',providers:{},...(window.__founderMock?{role:'founder',founderEligible:true,accountLabel:'kundari.ceo',passwordAccount:true,financeAdmin950:true}:{})};else if(String(u).endsWith('/snapshot/meta'))d={revision:null,updated:null};else if(String(u).endsWith('/snapshot/history'))d={revisions:[]};return Response.json(d)}if(String(u).includes('/api/region910/rates'))return Response.json({source:'ECB',date:new Date().toISOString().slice(0,10),rates:{EUR:1,MXN:20,USD:1.1}});if(String(u).includes('/api/kairumi/generate'))return new Response(JSON.stringify({text:'Revisión simulada: compara las cavidades con el fragmento.'}));const a=welcome[String(u).split('/').pop()];return a?new Response(Uint8Array.from(atob(a),c=>c.charCodeAt(0))):new Response('{}',{status:404})};function url(n){if(map.has(n))return map.get(n);let s=sources[n];if(!s)throw Error(n);s=s.replace(/(from\\s*['"]|import\\s*['"])(\\.\\/[^'"]+)(['"])/g,(_,a,b,c)=>a+url(b.slice(2))+c);const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));map.set(n,u);return u;}await import(url('app.js'));}''',{'sources':sources,'assets':assets,'welcome':welcome})

 page.wait_for_selector('#k900-first form',timeout=8000);page.locator('#k900-first button').click();page.wait_for_selector('.ki-entry-card');page.locator('[data-action=identity-local]').click();page.locator('[data-action=onboard-finish]').click();page.wait_for_selector('.k538-tour');page.locator('[data-tour=done]').click();page.locator('[data-tour=pause]').click()
 page.evaluate("window.__accountMock=true;__setFree();__newNote()")




 page.evaluate("__go('settings')")
 page.locator('a[href="#ki-appearance"]').click()
 page.wait_for_selector('#k52-studio .k52-controls')
 # baseline chrome matches when synchronized
 def colors():
  return page.evaluate("""() => [getComputedStyle(document.querySelector('.main>.topbar')).backgroundColor,getComputedStyle(document.querySelector('.sidebar')).backgroundColor]""")
 assert colors()[0]==colors()[1],colors()
 assert page.locator('#k52-studio .k52-fields').count()==0
 page.locator('[data-section=themes]').click()
 page.locator('[data-choice="theme"][data-value="sage"]').click()
 page.screenshot(path=str(output/'Kundari-09948-temas.png'),full_page=True)
 assert colors()[0]==colors()[1],colors()
 assert colors()[0]=='rgb(61, 101, 85)',colors()
 page.locator('[data-field=appearanceMode530]').select_option('dark')
 assert page.locator('body').get_attribute('data-appearance')=='dark'
 page.locator('[data-field=appearanceMode530]').select_option('light')
 expect(page.locator('.topbar .primary')).to_have_css('background-color','rgb(255, 255, 255)')
 page.locator('[data-section=background]').click()
 page.locator('[data-choice="ambient5711.kind"][data-value="mist"]').click()
 assert colors()[0]=='rgba(0, 0, 0, 0)',colors()
 page.locator('[data-choice="ambient5711.kind"][data-value="original"]').click()
 assert colors()[0]==colors()[1],colors()
 page.locator('[data-section=top]').click()
 page.locator('[data-choice="appearance9952.top.style"][data-value="floating"]').click()
 assert page.locator('body').get_attribute('data-k9952-top')=='floating'
 page.locator('[data-studio=cancel]').click()
 assert page.locator('body').get_attribute('data-k9952-top')=='uniform'
 page.locator('[data-section=top]').click()
 page.locator('[data-choice="appearance9952.top.style"][data-value="soft"]').click()
 page.locator('[data-studio=apply]').click()
 page.wait_for_timeout(300)
 assert page.evaluate('__state().profile.appearance9952.top.style')=='soft'
 page.evaluate('__render()')
 assert page.locator('body').get_attribute('data-k9952-top')=='soft'
 page.locator('[data-section=dock]').click()
 assert page.locator('[data-preview]').get_attribute('data-preview-device')=='iphone'
 assert page.locator('.k52-mock-dock').is_visible()
 assert page.locator('.k52-mock-side').is_hidden()
 page.locator('[data-choice="appearance9952.dock.style"][data-value="minimal"]').click()
 assert page.locator('[data-preview]').get_attribute('data-k9952-dock')=='minimal'
 def move(field,value):
  page.locator('[data-field="'+field+'"]').evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input",{bubbles:true}))}',str(value))
 move('appearance9952.dock.radius',23)
 assert page.locator('.k52-mock-dock').evaluate('(e)=>getComputedStyle(e).borderRadius')=='23px'
 move('appearance9952.dock.opacity',35)
 assert page.locator('[data-preview]').evaluate('(e)=>e.style.getPropertyValue("--k52-dock-bg")').startswith('color-mix')
 page.locator('[data-studio=apply]').click()
 page.wait_for_function('__state().profile.appearance9952.dock.radius===23')
 assert page.locator('[data-section=dock]').get_attribute('aria-current')=='page'
 page.locator('[data-section=side]').click()
 assert page.locator('[data-preview]').get_attribute('data-preview-device')=='mac'
 assert page.locator('.k52-mock-dock').is_hidden()
 assert page.locator('.k52-mock-side').is_visible()
 move('appearance9952.side.width',300)
 assert page.locator('body').evaluate('(e)=>e.style.getPropertyValue("--k271-sidebar-width")')=='300px'
 page.locator('[data-studio=apply]').click()
 page.wait_for_function('__state().profile.appearance9952.side.width===300')
 page.locator('[data-section=surface]').click()
 page.locator('[data-choice="appearance9952.surface.finish"][data-value="transparent"]').click()
 assert page.locator('#ki-appearance').evaluate('(e)=>getComputedStyle(e).opacity')=='1'
 for width,height in [(1440,900),(1024,768),(834,1194),(390,844),(320,640)]:
  page.set_viewport_size({'width':width,'height':height})
  page.wait_for_timeout(120)
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+2'),width
  page.screenshot(path=str(output/f'Kundari-09948-{width}.png'),full_page=True)
 page.set_viewport_size({'width':1440,'height':900})
 page.locator('[data-studio=cancel]').click()
 page.locator('.k52-settings-search input').fill('membresía')
 assert page.locator('a[href="#k287-billing"]').is_visible()
 assert page.locator('a[href="#k287-pet"]').is_hidden()
 page.locator('a[href="#k287-billing"]').click()
 assert page.locator('#k287-billing').is_visible()
 page.evaluate("""() => {const n=__state().notes[0];n.backdrop315={kind:'solid',color:'#eacaca',opacity:100};n.guide={paperColor:'#fafafa'};__go('notes');__flexSetView({mode:'cards'})}""")
 assert page.locator('.k52-note-stage').count()>0
 assert page.locator('.k52-note-sheet').first.evaluate('(e)=>getComputedStyle(e).backgroundColor')=='rgb(250, 250, 250)'
 assert not errors,errors
 page.screenshot(path=str(output/'Kundari-09948-biblioteca.png'),full_page=True)
 print('PASS: apariencia real, cromática, cancelación, guardado, miniaturas y tamaños')
 b.close()
