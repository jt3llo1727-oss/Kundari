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
sources['app.js']=sources['app.js'].replace('const view=sessionView574(info,currentScope569());if(view===','const view=window.__accountMock&&!window.__founderMock?\'match\':sessionView574(info,currentScope569());if(view===')
sources['app.js']+='\nwindow.__newNote=newNote;window.__openNote=openNote;window.__titleStyle=titleStyle540;window.__setAppearance23=(mode)=>{state.profile.appearanceMode530=mode;applyCustomTheme()};window.__folderDialog=folderDialog;window.__notebookCoverDialog=notebookCoverDialog;window.__notebookCreate=notebookCreate;window.__openNotebook=openNotebook;window.__bookCover=bookCover;window.__subjectTile=subjectTile;window.__go=go;window.__act=action;window.__state=()=>state;window.__render=render;window.__persist=persist;window.__form=formDialog;window.__health=healthDialog;window.__account=accountDialog;window.__ownerSetup=founderSetup997;window.__premium= premiumDialog999;window.__setFree=()=>{const email="demo@example.test";setScope569(accountScope569({email}));sessionInfo574={account:{email},access:{role:"free",active:false}};};window.__setFounder=()=>{const email="demo@example.test";setScope569(accountScope569({email}));sessionInfo574={account:{email},role:"founder",founderEligible:true,accountLabel:"kundari.ceo",passwordAccount:true};};'
sources['app.js']=sources['app.js'].replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
assets={str(f.relative_to(root)):'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/mascotas').glob('polish-*.png'))+list((root/'assets/mascotas').glob('identity370-*.png'))+[root/'assets/mascotas/cerbero-marcha.png',root/'assets/mascotas/camaleon-marcha.png']}
welcome={f.name:base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/welcome362').iterdir())+list((root/'assets/class510').iterdir())}
# Create actual ESM modules in dependency order using blob URLs. No server/navigation needed.
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process']);page=b.new_page(viewport={'width':1440,'height':900});page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content('<link rel="icon" href="data:,"/><style>'+ (root/'styles.css').read_text().replace('assets/kundari-official-mask544.png','data:image/png;base64,'+base64.b64encode((root/'assets/kundari-official-mask544.png').read_bytes()).decode()).replace('assets/composition-seamless.png','data:image/png;base64,'+base64.b64encode((root/'assets/composition-seamless.png').read_bytes()).decode())+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>');page.evaluate('''async ({sources,assets,welcome})=>{const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){prop.set.call(this,assets[v]||v)}});const map=new Map();window.__saved=undefined;const ls=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>ls.get(k)??null,setItem:(k,v)=>ls.set(k,v),removeItem:k=>ls.delete(k)}});new MutationObserver(()=>{for(const i of document.images){const a=i.getAttribute('src');if(assets[a])i.src=assets[a];}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});window.fetch=async (u,opts)=>{if(window.__accountMock&&String(u).includes('/api/account/')){let d={};if(String(u).endsWith('/status'))d={account:{email:'demo@example.test'},mode:'local',providers:{},...(window.__founderMock?{role:'founder',founderEligible:true,accountLabel:'kundari.ceo',passwordAccount:true,financeAdmin950:true}:{})};else if(String(u).endsWith('/snapshot/meta'))d={revision:null,updated:null};else if(String(u).endsWith('/snapshot/history'))d={revisions:[]};return Response.json(d)}if(String(u).includes('/api/region910/rates'))return Response.json({source:'ECB',date:new Date().toISOString().slice(0,10),rates:{EUR:1,MXN:20,USD:1.1}});if(String(u).includes('/api/kairumi/generate'))return new Response(JSON.stringify({text:'Revisión simulada: compara las cavidades con el fragmento.'}));const a=welcome[String(u).split('/').pop()];return a?new Response(Uint8Array.from(atob(a),c=>c.charCodeAt(0))):new Response('{}',{status:404})};function url(n){if(map.has(n))return map.get(n);let s=sources[n];if(!s)throw Error(n);s=s.replace(/(from\\s*['"]|import\\s*['"])(\\.\\/[^'"]+)(['"])/g,(_,a,b,c)=>a+url(b.slice(2))+c);const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));map.set(n,u);return u;}await import(url('app.js'));}''',{'sources':sources,'assets':assets,'welcome':welcome})

 page.wait_for_selector('#k900-first form',timeout=8000);page.locator('#k900-first button').click();page.wait_for_selector('.ki-entry-card');page.locator('[data-action=identity-local]').click();page.locator('[data-action=onboard-finish]').click();page.wait_for_selector('.k538-tour');page.locator('[data-tour=done]').click();page.locator('[data-tour=pause]').click()
 page.evaluate("window.__accountMock=true;__setFree();__newNote()")
 page.locator('#note-title').fill('Urgencias médicas')
 page.locator('#note-title').focus()
 page.locator('[data-k281-cmd=justifyCenter]').first.click()
 assert page.locator('#note-title').evaluate('e=>getComputedStyle(e).textAlign')=='center'
 page.locator('[data-k281-proxy=font-format]').select_option('f1')
 assert 'Arial' in page.locator('#note-title').evaluate('e=>getComputedStyle(e).fontFamily')
 page.locator('#k568-font-size').fill('28');page.locator('#k568-font-size').press('Tab')
 assert abs(float(page.locator('#note-title').evaluate('e=>parseFloat(getComputedStyle(e).fontSize)'))-28*4/3)<1
 page.locator('[data-k281-cmd=italic]').first.click()
 assert page.locator('#note-title').evaluate('e=>getComputedStyle(e).fontStyle')=='italic'
 page.locator('[data-k281-cmd=bold]').first.click()
 assert page.locator('#note-title').evaluate('e=>getComputedStyle(e).fontWeight')=='400'
 page.locator('#note-title').focus();page.locator('[data-action=k533-color-palette][data-id=ink]').first.click();page.locator('#dialog-form input[name=color]').fill('#722c40');page.locator('#dialog-form button[type=submit]').click();assert page.locator('#note-title').evaluate('e=>getComputedStyle(e).color')=='rgb(114, 44, 64)'
 page.screenshot(path=str(output/'Kundari-09925-titulo.png'))
 n=page.evaluate('__state().notes.find(n=>n.title==="Urgencias médicas")');assert n['titleStyle540']['align']=='center'
 page.evaluate("__openNote("+json.dumps(n['id'])+")")
 assert page.locator('#note-title').evaluate('e=>getComputedStyle(e).textAlign')=='center'
 page.locator('#editor').click(position={'x':100,'y':160});page.keyboard.type('Texto independiente')
 page.locator('[data-k281-cmd=justifyLeft]').first.click()
 assert page.locator('#note-title').evaluate('e=>getComputedStyle(e).textAlign')=='center'
 page.locator('.k540-document-menu > summary').click();page.locator('.k540-title-style > summary').click();page.locator('[data-title540=hidden]').check();assert not page.locator('#note-title').is_visible();page.locator('[data-title540=hidden]').uncheck();assert page.locator('#note-title').is_visible()
 page.evaluate("__go('market')")
 page.locator('[data-mk=preview][data-key=official-2]').first.click();page.locator('.k317-viewer').wait_for();page.locator('[data-mk=zoom317][data-key="50"]').click();page.screenshot(path=str(output/'Kundari-09925-plantilla.png'))
 assert 'Práctica Cornell' in page.locator('.k317-viewer').inner_text()
 assert not errors,errors
 print('PASS title alignment, font, size, italic, bold, reopen, body isolation and official template preview');b.close()
