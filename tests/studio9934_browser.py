from playwright.sync_api import sync_playwright
from pathlib import Path
import re,base64,json,os
assets={}
root=Path(__file__).resolve().parents[1]/'public'
output=Path(os.environ.get('KUNDARI_SCREENSHOTS',str(root.parent/'test-results')));output.mkdir(parents=True,exist_ok=True)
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
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process']);page=b.new_page(viewport={'width':1440,'height':900});page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content('<link rel="icon" href="data:,"/><style>'+ (root/'styles.css').read_text().replace('assets/kundari-official-mask544.png','data:image/png;base64,'+base64.b64encode((root/'assets/kundari-official-mask544.png').read_bytes()).decode()).replace('assets/composition-seamless.png','data:image/png;base64,'+base64.b64encode((root/'assets/composition-seamless.png').read_bytes()).decode())+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>');page.evaluate('''async ({sources,assets,welcome})=>{const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){prop.set.call(this,assets[v]||v)}});const map=new Map();window.__saved=undefined;const ls=new Map(),ss=new Map();for(const [key,store] of [['localStorage',ls],['sessionStorage',ss]])Object.defineProperty(window,key,{value:{getItem:k=>store.get(k)??null,setItem:(k,v)=>store.set(k,v),removeItem:k=>store.delete(k),clear:()=>store.clear()}});new MutationObserver(()=>{for(const i of document.images){const a=i.getAttribute('src');if(assets[a])i.src=assets[a];}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});window.fetch=async (u,opts)=>{if(window.__accountMock&&String(u).includes('/api/account/')){let d={};if(String(u).endsWith('/status'))d={account:{email:'demo@example.test'},mode:'local',providers:{},...(window.__founderMock?{role:'founder',founderEligible:true,accountLabel:'kundari.ceo',passwordAccount:true,financeAdmin950:true}:{})};else if(String(u).endsWith('/snapshot/meta'))d={revision:null,updated:null};else if(String(u).endsWith('/snapshot/history'))d={revisions:[]};return Response.json(d)}if(String(u).includes('/api/region910/rates'))return Response.json({source:'ECB',date:new Date().toISOString().slice(0,10),rates:{EUR:1,MXN:20,USD:1.1}});if(String(u).includes('/api/kairumi/generate'))return new Response(JSON.stringify({text:'Revisión simulada: compara las cavidades con el fragmento.'}));const a=welcome[String(u).split('/').pop()];return a?new Response(Uint8Array.from(atob(a),c=>c.charCodeAt(0))):new Response('{}',{status:404})};function url(n){if(map.has(n))return map.get(n);let s=sources[n];if(!s)throw Error(n);s=s.replace(/(from\\s*['"]|import\\s*['"])(\\.\\/[^'"]+)(['"])/g,(_,a,b,c)=>a+url(b.slice(2))+c);const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));map.set(n,u);return u;}await import(url('app.js'));}''',{'sources':sources,'assets':assets,'welcome':welcome})

 print('BOOT',page.locator('body').inner_text()[:1200],errors,flush=True);page.wait_for_selector('#k900-first form',timeout=8000);page.locator('#k900-first button').click();page.wait_for_selector('.ki-entry-card');page.locator('[data-action=identity-local]').click();page.locator('[data-action=onboard-finish]').click();page.wait_for_selector('.k538-tour');page.locator('[data-tour=done]').click();page.locator('[data-tour=pause]').click()
 page.evaluate("window.__accountMock=true;__setFree();__newNote()")

 # 0.99.34: real controls and renderer, isolated storage; no provider calls.
 page.evaluate("__state().profile.editorToolLayout='top';__render()")
 page.wait_for_selector('.k9929-panel-tools')
 page.evaluate("document.querySelector('#editor').focus();document.querySelector('#editor').innerHTML='<p>Texto de prueba</p>';const r=document.createRange();r.selectNodeContents(document.querySelector('#editor p'));window.getSelection().removeAllRanges();window.getSelection().addRange(r)")
 page.keyboard.press('Control+Shift+k')
 page.wait_for_selector('.k9930-tool-search')
 page.locator('.k9930-tool-search input').fill('negrita')
 assert page.locator('.k9930-tool-search [role=list] button').count()>=1
 page.locator('.k9930-tool-search input').press('Enter')
 page.wait_for_timeout(200)
 assert page.locator('#editor').evaluate("e=>!!e.querySelector('b,strong,[style*=bold]')")
 print('PASS search + keyboard + selection format',flush=True)
 page.screenshot(path=str(output/'Kundari-09934-editor.png'))
 page.evaluate('__folderDialog(null)');page.wait_for_selector('.k9934-studio');assert page.locator('.k9934-quick-panel').is_visible();page.locator('.k9934-quick-panel [name=name]').fill('Urgencias');assert page.locator('#k16-cover-preview').inner_text().find('Urgencias')>=0;page.locator('[data-create9934=advanced]').click()
 page.locator('.k9934-studio-shortcuts button:has-text("Patrón")').click()
 page.locator('.k9934-pattern-search input').fill('marmoleado')
 assert page.locator('.k28-patterns button:visible').count()==1
 page.locator('.k28-patterns [data-k28-pattern=composition]').click()
 page.wait_for_timeout(250)
 assert page.locator('#k16-cover-preview .ks-pattern-composition').count()==1
 page.locator('[data-studio9934=undo]').click();assert page.locator('#k16-cover-preview .ks-pattern-composition').count()==0
 page.locator('[data-studio9934=redo]').click();assert page.locator('#k16-cover-preview .ks-pattern-composition').count()==1
 page.locator('[data-preview9934=list]').click();assert page.locator('#k16-cover-preview .ks-art-compact').count()==1
 page.locator('[data-preview9934=mosaic]').click();assert page.locator('#k16-cover-preview .ks-pattern-composition').count()==1
 page.locator('.k9934-pattern-search input').fill('')
 page.screenshot(path=str(output/'Kundari-09934-carpeta.png'))
 print('PASS folder pattern search, history, renderer views',flush=True)
 page.evaluate("document.querySelector('#modal').close();__notebookCreate()")
 page.wait_for_selector('.k9934-studio');assert page.locator('.k9934-quick-panel').is_visible();page.locator('[data-create9934=advanced]').click()
 page.locator('.k9934-studio-shortcuts button:has-text("Patrón")').click()
 page.locator('.k9934-pattern-search input').fill('marmoleado')
 assert page.locator('[data-kn-choice=pattern]:visible').count()==1
 page.locator('[data-kn-choice=pattern][data-value=composition]').click()
 assert page.locator('#kn-cover-preview .k16-composition').count()==1
 page.locator('.k9934-pattern-search input').fill('')
 page.screenshot(path=str(output/'Kundari-09934-cuaderno.png'))
 page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(300);page.evaluate("document.querySelector('#modal').scrollTop=0");stage=page.locator('.kn-stage').bounding_box();controls=page.locator('.kn-controls').bounding_box();assert stage['y']+stage['height']<=controls['y']+1,(stage,controls)
 page.screenshot(path=str(output/'Kundari-09934-cuaderno-movil.png'))
 print('PASS notebook renderer and mobile viewport',flush=True)
 assert not errors,errors
 b.close()
