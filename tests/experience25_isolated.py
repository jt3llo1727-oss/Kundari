"""First Experience UI with mock storage; actual UI modules."""
from pathlib import Path
import re, json, base64, io, zipfile, xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'public'
modules=['kiremi-widget','kairumi-experience','connect-model','connect','first-experience','audio-learning-model','audio-learning','learning-model','learning','market-model','market','academic-model','academic','personalization','study-model','study-center','audio-model','audio-studio','ink-model','ink-studio','craft-tools','free-canvas','word-tools','billing','library-model','library','creative','fonts','reliability','model','editor-tools','docx-export','document-exchange','print-preview','ferret-rig','animal-rigs','ferret-sprites','chameleon-sprites','raccoon-sprites','cerberus-sprites','pet-motion','kairumi-model','kairumi','kairumi-intent','interactive-blocks','kairumi-core','kairumi-personal']
def bundle(name):
    s=(root/(name+'.js')).read_text().replace('import.meta.url','location.href')
    s=re.sub(r"import\s*\{([^}]+)\}\s*from\s*'\./([^']+)\.js';",lambda m:'const {'+m[1]+'}=modules['+json.dumps(m[2])+'];',s)
    exports=[]
    def exp(m):
        decl=m[1];exports.append(m[2]);return decl+' '+m[2]
    # Some modules export multiple const names on one line: capture each declaration from actual syntax.
    s=re.sub(r'export\s+(const|function|async function|let|class)\s+(\w+)',exp,s)
    # Explicit known comma declarations exported by sprite modules; first names otherwise captured.
    for extra in {'ferret-sprites':['CELL_W','CELL_H','COLS'],'chameleon-sprites':['CELL_W','CELL_H','COLS'],'raccoon-sprites':['CELL_W','CELL_H','COLS'],'cerberus-sprites':['CELL_W','CELL_H','COLS'],'ferret-rig':['FERRET_DUTY','FERRET_VIEW_WIDTH']}.get(name,[]):
        if re.search(r'\b'+extra+r'\s*=',s) and extra not in exports: exports.append(extra)
    return s+'\nreturn {'+','.join(exports)+'};'
def setup(q, saved=None):
    q.set_default_timeout(5000)
    q.set_content('<style>'+ (root/'styles.css').read_text()+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>')
    code='const modules={};\n'+'\n'.join('modules['+json.dumps(n)+']=(()=>{'+bundle(n)+'})();' for n in modules)
    code+='\nmodules.storage={load:async()=>structuredClone(window.__snapshot),save:async v=>{window.__snapshot=structuredClone(v)},putBlob:async()=>{},getBlob:async()=>new Blob([new Uint8Array([82,73,70,70,36,0,0,0,87,65,86,69,102,109,116,32,16,0,0,0,1,0,1,0,64,31,0,0,128,62,0,0,2,0,16,0,100,97,116,97,0,0,0,0])],{type:"audio/wav"}),delBlob:async()=>{},replaceAll:async v=>{window.__snapshot=structuredClone(v)}};'
    app=(root/'app.js').read_text();app=re.sub(r"import\s*\{([^}]+)\}\s*from\s*'\./([^']+)\.js';",lambda m:'const {'+m[1]+'}=modules['+json.dumps(m[2])+'];',app)
    app=app.replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
    # Inline the official static assets for screenshots only, since HTTP navigation is blocked here.
    for path,mime in [('assets/books.svg','image/svg+xml'),('assets/logo-referencia.png','image/png'),('assets/icon-192.png','image/png'),('assets/kairumi-cerbero.svg','image/svg+xml')]:
        app=app.replace(path,'data:'+mime+';base64,'+base64.b64encode((root/path).read_bytes()).decode())
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,commitEditor,action,sanitize,k216InsertBlock,k216Toggle};'
    q.evaluate("""saved=>{window.__snapshot=saved;window.__requests=[];window.fetch=async(url,opts)=>{if(url.endsWith('/status'))return new Response(JSON.stringify({configured:true,model:'modelo-prueba',visionConfigured:true}));const body=JSON.parse(opts.body);window.__requests.push(body);return new Response(JSON.stringify({text:'Texto revisado',truncated:false,review:{status:'revised',issues:['Se conservó la frase']}}));};window.__local=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>window.__local.get(k)??null,setItem:(k,v)=>window.__local.set(k,v),removeItem:k=>window.__local.delete(k)}})}""",saved)
    q.evaluate('(async()=>{'+code+'})()')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);q=b.new_page(viewport={'width':1440,'height':1000});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));setup(q)
    q.locator('[data-action="onboard-finish"]').click();q.locator('.k16-book-item').wait_for();assert q.locator('.k16-book-item').count()==1
    # No mascot: same chat shows Kairumi identity.
    q.evaluate("window.__test.go('kairumi')");q.locator('.k25-identity h1').wait_for();assert q.locator('.k25-identity h1').inner_text()=='Kairumi'
    assert q.locator('[data-kp=companion]').count()==0
    q.locator('[data-kp=options-toggle]').click();q.get_by_text('● modelo-prueba').wait_for();q.locator('[data-kp=options-toggle]').click()
    q.locator('[data-kp=compose-options]').click();q.locator('#k24-review').check();q.locator('[data-kp=compose-options]').click();assert q.locator('#k24-review').is_hidden()
    q.locator('#kpi-input').fill('Conserva mis instrucciones');q.locator('#kpi-form button[type=submit]').click();q.get_by_text('Texto revisado',exact=True).wait_for();assert q.evaluate('window.__requests.at(-1).review') is True;assert q.evaluate('window.__requests.at(-1).companion') is False
    q.locator('[data-kp=history-toggle]').click();assert q.locator('.kpi-history-row:visible').count()==1;q.locator('[data-kp=history-toggle]').click()
    q.evaluate("window.__test.getState().profile.pet='Dinosaurio';window.__test.getState().profile.petName='Nube';window.__test.go('home');window.__test.go('kairumi')")
    assert q.locator('.k25-identity h1').inner_text()=='Nube';assert q.get_by_text('Texto revisado',exact=True).count()==1
    q.locator('#kpi-input').fill('Continuemos');q.locator('#kpi-form button[type=submit]').click();q.wait_for_function("window.__requests.at(-1).companionName==='Nube'");q.wait_for_function("document.querySelectorAll('.kpi-message.assistant').length===2");assert q.evaluate('window.__requests.at(-1).companion') is True
    q.evaluate("window.__test.k216Toggle()")
    assert q.locator('#k216-dock').is_visible();assert q.locator('#k216-dock .kpi-message.assistant').count()==2
    # Ensure same chat stays accessible across navigation; history not duplicated.
    q.evaluate("window.__test.go('kairumi')");assert q.locator('.kpi-message.assistant').count()==2
    q.locator('[data-kp=history-toggle]').click();assert q.locator('.kpi-history-row:visible').count()==1;q.locator('[data-kp=history-toggle]').click()
    q.locator('[data-kp=new]').click();q.locator('.kpi-welcome').wait_for()
    for im in q.locator('.k25-identity img,.kpi-orb img').element_handles():
        src=im.get_attribute('src');f=root/src
        if f.exists(): im.evaluate('(e,u)=>e.src=u',('data:image/svg+xml;base64,' if f.suffix=='.svg' else 'data:image/png;base64,')+base64.b64encode(f.read_bytes()).decode())
    q.screenshot(path='/mnt/data/Kundari-v0.25-chat.png')
    q.evaluate("window.__test.go('pet');window.__test.k216Toggle()")
    # five mascots keep selectable and existing sources
    q.evaluate("window.__test.getState().profile.pet='Dinosaurio';window.__test.go('pet')")
    for im in q.locator('img[src^="assets/mascotas/"]').element_handles():
        f=root/im.get_attribute('src');im.evaluate('(e,u)=>e.src=u',('data:image/svg+xml;base64,' if f.suffix=='.svg' else 'data:image/png;base64,')+base64.b64encode(f.read_bytes()).decode())
    q.screenshot(path='/mnt/data/Kundari-v0.25-kiremi.png');assert not errors,errors
    q.set_viewport_size({'width':390,'height':844});q.evaluate("window.__test.go('kairumi')");assert q.locator('.k25-identity h1').inner_text()=='Nube';assert q.locator('[data-kp=dictate]').is_visible();assert not errors,errors
    print('PASS: un solo chat, nombre dinámico, mismo historial al navegar, micrófono y opciones, vista móvil. Modelo y almacenamiento simulados.');b.close()
