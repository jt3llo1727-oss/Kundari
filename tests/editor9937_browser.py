from playwright.sync_api import sync_playwright
from pathlib import Path
import re,base64,json
assets={}
root=Path(__file__).resolve().parents[1]/'public'
output=Path(__import__('os').environ.get('KUNDARI_TEST_OUTPUT','artifacts/editor9937'));output.mkdir(parents=True,exist_ok=True)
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
 b=p.chromium.launch(executable_path=__import__('os').environ.get('KUNDARI_CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--disable-software-rasterizer','--use-gl=disabled','--no-zygote','--single-process']);page=b.new_page(viewport={'width':1440,'height':900});page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content('<link rel="icon" href="data:,"/><style>'+ (root/'styles.css').read_text().replace('assets/kundari-official-mask544.png','data:image/png;base64,'+base64.b64encode((root/'assets/kundari-official-mask544.png').read_bytes()).decode()).replace('assets/composition-seamless.png','data:image/png;base64,'+base64.b64encode((root/'assets/composition-seamless.png').read_bytes()).decode())+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>');page.evaluate('''async ({sources,assets,welcome})=>{const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){prop.set.call(this,assets[v]||v)}});const map=new Map();window.__saved=undefined;const ls=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>ls.get(k)??null,setItem:(k,v)=>ls.set(k,v),removeItem:k=>ls.delete(k)}});new MutationObserver(()=>{for(const i of document.images){const a=i.getAttribute('src');if(assets[a])i.src=assets[a];}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});window.fetch=async (u,opts)=>{if(window.__accountMock&&String(u).includes('/api/account/')){let d={};if(String(u).endsWith('/status'))d={account:{email:'demo@example.test'},mode:'local',providers:{},...(window.__founderMock?{role:'founder',founderEligible:true,accountLabel:'kundari.ceo',passwordAccount:true,financeAdmin950:true}:{})};else if(String(u).endsWith('/snapshot/meta'))d={revision:null,updated:null};else if(String(u).endsWith('/snapshot/history'))d={revisions:[]};return Response.json(d)}if(String(u).includes('/api/region910/rates'))return Response.json({source:'ECB',date:new Date().toISOString().slice(0,10),rates:{EUR:1,MXN:20,USD:1.1}});if(String(u).includes('/api/kairumi/generate'))return new Response(JSON.stringify({text:'Revisión simulada: compara las cavidades con el fragmento.'}));const a=welcome[String(u).split('/').pop()];return a?new Response(Uint8Array.from(atob(a),c=>c.charCodeAt(0))):new Response('{}',{status:404})};function url(n){if(map.has(n))return map.get(n);let s=sources[n];if(!s)throw Error(n);s=s.replace(/(from\\s*['"]|import\\s*['"])(\\.\\/[^'"]+)(['"])/g,(_,a,b,c)=>a+url(b.slice(2))+c);const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));map.set(n,u);return u;}await import(url('app.js'));}''',{'sources':sources,'assets':assets,'welcome':welcome})

 page.wait_for_selector('#k900-first form',timeout=8000);page.locator('#k900-first button').click();page.wait_for_selector('.ki-entry-card');page.locator('[data-action=identity-local]').click();page.locator('[data-action=onboard-finish]').click();page.wait_for_selector('.k538-tour');page.locator('[data-tour=done]').click();page.locator('[data-tour=pause]').click()
 page.evaluate("window.__accountMock=true;__setFree();__newNote()")


 # Actual app modules, disposable local fixture; no production account.
 page.evaluate("__state().profile.editorToolLayout='top';__render()")
 page.wait_for_selector('[data-hybrid9934=true]')
 assert page.locator('.k281-ribbon').is_visible()
 page.locator('.k533-tab[data-id=start]').click()
 assert page.locator('.k281-ribbon').is_visible()
 page.locator('.k533-tab[data-id=start]').click()
 assert page.locator('.k281-ribbon').is_visible()
 page.locator('.k533-tab[data-id=start]').click()
 page.evaluate("""()=>{const ed=document.querySelector('#editor');ed.innerHTML='<p>Texto de prueba</p>';__commit26();}""")
 page.locator('#editor p').first.click()
 page.locator('[data-editorial9932=selection]').click()
 assert page.evaluate("getSelection().toString()")=='Texto de prueba'
 page.locator('.k281-ribbon [data-k281-cmd=bold]').click()
 assert page.locator('#editor').evaluate("e=>!!e.querySelector('b,strong,[style*=font-weight]')")
 page.evaluate("()=>{const ed=document.querySelector('#editor');ed.textContent='Párrafo sin etiqueta';__commit26();}")
 page.locator('#editor').click()
 page.locator('[data-editorial9932=selection]').click()
 assert page.evaluate("getSelection().toString()")=='Párrafo sin etiqueta'
 page.locator('[data-editorial9932=hand]').click()
 assert page.locator('#ki-root').is_visible()
 page.evaluate("document.querySelector('#modal').close()")
 page.locator('[data-panel9929=right]').click()
 assert page.locator('.k9929-right').is_visible()
 assert page.locator('.k9932-property summary').all_text_contents()==['Texto','Párrafo','Página','Diseño','Fondo','Herramientas']
 page.locator('.k9929-right input[type=search]').fill('fondo')
 assert page.locator('.k9932-property:visible summary').all_text_contents()==['Fondo']
 page.locator('.k9929-right [data-close9929]').click()
 for width,height in [(1440,900),(834,1194),(390,844)]:
  page.set_viewport_size({'width':width,'height':height})
  for tab in ['start','insert','design','draw','study','view']:
   button=page.locator(f'.k533-tab[data-id={tab}]')
   if button.get_attribute('aria-pressed')!='true' or (tab!='start' and button.get_attribute('aria-expanded')!='true'): button.click()
   assert page.locator(f'.k533-tab[data-id={tab}]').get_attribute('aria-pressed')=='true'
   assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),(width,tab)
   if tab!='start':
    panel=page.locator(f'[data-category9933={tab}]')
    assert panel.is_visible(),(width,tab)
    assert page.locator('.k9938-context-actions button:visible').count()==6,(width,tab)
    assert page.locator('.k9935-category-pane').is_visible() and page.locator('.k9938-context-ribbon').is_visible() and not page.locator('.k281-ribbon').is_visible()
    assert panel.evaluate('e=>e.scrollWidth<=e.clientWidth+1'),(width,tab)
    if tab=='design': page.wait_for_timeout(180);page.screenshot(path=str(output/f'Kundari-09939-{width}-design.png'))
   assert page.locator('.k533-tabs').evaluate("e=>e.scrollWidth<=e.clientWidth+1"),(width,tab)
   if width==1440 and tab=='start':
    assert page.locator('.k281-ribbon').evaluate("e=>{const last=e.lastElementChild.getBoundingClientRect(),r=e.getBoundingClientRect();return r.right-last.right<20}"),'desktop ribbon must reach right edge'
   if width==390 and tab=='start':
    assert page.locator('.k281-ribbon').evaluate("e=>e.scrollWidth<=e.clientWidth+1"),'mobile ribbon overflow'
  page.locator('.k533-tab[data-id=start]').click()
  page.screenshot(path=str(output/f'Kundari-09939-{width}.png'))
 page.set_viewport_size({'width':1440,'height':900})
 page.locator('#editor').click()
 page.locator('.k9939-style-picker').click()
 assert page.locator('.k9939-popup').is_visible()
 page.locator('.k9939-preview-h2').click()
 assert page.locator('#editor h2').count()>=1
 page.locator('.k9939-size-picker').click()
 page.locator('.k9939-size-grid button').filter(has_text=re.compile('^18$')).click()
 assert page.locator('#k568-font-size').get_attribute('type')=='text'
 assert page.locator('#k568-font-size').input_value()=='18'
 page.locator('.k9939-font-picker').click()
 assert page.locator('.k9939-popup input[type=search]').is_visible()
 page.keyboard.press('Escape')
 assert not page.locator('.k9939-popup').is_visible()
 page.locator('.k9939-spacing-picker').click()
 page.locator('.k9939-popup button').filter(has_text=re.compile('^1,5$')).click()
 assert page.locator('#editor h2').first.evaluate('e=>e.style.lineHeight')=='1.5'
 page.locator('.k9937-favorite-open').click()
 assert page.locator('.k9937-favorite-menu').is_visible()
 assert page.locator('.k9937-favorite-menu button').count()>=2
 page.keyboard.press('Escape')
 assert not page.locator('.k9937-favorite-menu').is_visible()
 page.locator('.k533-tab[data-id=design]').click()
 if not page.locator('.k9935-category-pane').is_visible():page.locator('.k533-tab[data-id=design]').click()
 page.locator('.k9936-filter').fill('zzzz')
 assert 'No hay coincidencias' in page.locator('.k9937-tool-count').inner_text()
 assert page.locator('.k9935-category-pane .k9933-category-row:visible').count()==0
 assert page.locator('.k9938-context-actions button:visible').count()==0
 assert page.locator('.k9935-category-pane details:visible').count()==0
 page.locator('.k9936-filter').fill('')
 assert page.locator('.k9935-category-pane .k9933-category-row:visible').count()>0
 assert page.locator('.k533-tab > svg').count()==6
 page.locator('.k9936-filter').fill('galería de títulos')
 assert page.locator('.k9937-tool-count').inner_text().startswith('1 ')
 page.locator('.k9935-category-pane [data-action=k9936-studio]').first.click()
 assert page.locator('.k9936-preview').is_visible()
 page.locator('.k9936-design-form input[name=title]').fill('Conceptos generales')
 page.screenshot(path=str(output/'Kundari-09939-estudio.png'))
 page.locator('.k9936-design-form button[type=submit]').click()
 assert 'Conceptos generales' in page.locator('#editor').inner_text()
 page.evaluate("()=>{const ed=document.querySelector('#editor');ed.innerHTML='<table><tbody><tr><td>Uno</td><td>Dos</td></tr><tr><td>Tres</td><td>Cuatro</td></tr></tbody></table>';__commit26();}")
 page.locator('#editor td').first.click()
 page.wait_for_timeout(100)
 page.evaluate("__act('table-tools','',{})")
 assert page.locator('.k9937-table-sample').is_visible()
 page.locator('#cell-color').fill('#e8bace')
 page.screenshot(path=str(output/'Kundari-09939-tabla.png'))
 page.locator('[data-action=table-colors]').click()
 assert page.locator('#editor td').first.evaluate("e=>e.style.backgroundColor")=='rgb(232, 186, 206)'
 page.locator('.k533-tab[data-id=draw]').click()
 page.locator('[data-action=k9933-draw][data-id=marker]').click()
 assert page.locator('#ki-root [data-tool=marker]').get_attribute('aria-pressed')=='true'
 page.evaluate("document.querySelector('#modal').close()")
 page.locator('.k533-tab[data-id=study]').click()
 page.locator('[data-action=k9933-study][data-id=cards]').click()
 assert page.locator('[data-sc=tab][data-key=cards]').get_attribute('aria-pressed')=='true'
 page.evaluate("document.querySelector('#modal').close()")
 page.evaluate("__openNote(__state().notes.at(-1).id);__act('free-canvas','',{})")
 assert page.locator('.k9937-canvas-thumb svg').count()==1
 page.locator('[data-kd=page-add]').click()
 assert page.locator('.k9937-canvas-thumb svg').count()==2
 page.screenshot(path=str(output/'Kundari-09939-lienzo.png'))
 page.evaluate("document.querySelector('#modal').close()")
 page.evaluate("()=>{const p=__state().profile;p.theme='ocean';p.sidebarMode='icons';__setAppearance23('light');__render();}")
 page.wait_for_selector('.k281-ribbon')
 page.locator('.k533-tab[data-id=design]').click()
 if not page.locator('.k9935-category-pane').is_visible():page.locator('.k533-tab[data-id=design]').click()
 page.wait_for_timeout(250)
 assert page.locator('.k533-tab[data-id=design]').evaluate("e=>getComputedStyle(e).backgroundColor===getComputedStyle(document.querySelector('.k9930-share')).backgroundColor")
 assert page.locator('.k9935-category-pane [data-action=k9936-studio]').first.get_attribute('aria-label')=='Galería de títulos y recuadros'
 assert page.locator('.k9935-category-pane [data-action=k9936-studio]').first.inner_text()=='Galería'
 page.screenshot(path=str(output/'Kundari-09939-oceano.png'))
 page.evaluate("__setAppearance23('dark')")
 page.wait_for_timeout(250)
 page.screenshot(path=str(output/'Kundari-09939-oscuro.png'))
 assert not errors,errors
 b.close()
 print('PASS: fixed formatting, category panel, real editor actions, desktop/tablet/mobile overflow')
