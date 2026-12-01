"""First Experience UI with mock storage; actual UI modules."""
from pathlib import Path
import re, json, base64, io, zipfile, xml.etree.ElementTree as ET
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'public'
modules=['kiremi-widget','kairumi-experience','connect-model','connect','first-experience','audio-learning-model','audio-learning','learning-model','learning','market-model','market','academic-model','workspace27','academic','personalization','study-model','study-center','audio-model','audio-studio','ink-model','ink-studio','craft-tools','free-canvas','word-tools','billing','library-model','library','creative','fonts','reliability','model','editor-tools','docx-export','document-exchange','print-preview','ferret-rig','animal-rigs','ferret-sprites','chameleon-sprites','raccoon-sprites','cerberus-sprites','pet-motion','kairumi-model','kairumi','kairumi-intent','interactive-blocks','kairumi-core','kairumi-personal']
def bundle(name):
    s=(root/(name+'.js')).read_text().replace('import.meta.url','location.href')
    if name=='kairumi-personal':s=s.replace('assets/kairumi-sun.svg','data:image/svg+xml;base64,'+base64.b64encode((root/'assets/kairumi-sun.svg').read_bytes()).decode())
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
    for path,mime in [('assets/books.svg','image/svg+xml'),('assets/logo-referencia.png','image/png'),('assets/icon-192.png','image/png'),('assets/kairumi-sun.svg','image/svg+xml')]:
        app=app.replace(path,'data:'+mime+';base64,'+base64.b64encode((root/path).read_bytes()).decode())
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,commitEditor,action,sanitize,k216InsertBlock,k216Toggle};'
    q.evaluate("""saved=>{window.__snapshot=saved;window.__requests=[];window.fetch=async(url,opts)=>{if(url.endsWith('/status'))return new Response(JSON.stringify({configured:true,model:'modelo-prueba',visionConfigured:true,webConfigured:true}));const body=JSON.parse(opts.body);window.__requests.push(body);return new Response(JSON.stringify({text:'Texto revisado',sources:body.webQuery?[{url:'https://example.org/',title:'Fuente de prueba'}]:undefined,truncated:false,review:{status:'revised',issues:['Se conservó la frase']}}));};window.__local=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>window.__local.get(k)??null,setItem:(k,v)=>window.__local.set(k,v),removeItem:k=>window.__local.delete(k)}})}""",saved)
    q.evaluate('(async()=>{'+code+'})()')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);q=b.new_page(viewport={'width':1440,'height':1100});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));setup(q)
    q.locator('[data-action="onboard-finish"]').click();q.locator('.hw-home').wait_for()
    q.evaluate("""()=>{const s=window.__test.getState();s.folders=[['card','Cardiología','#963c49'],['neuro','Neurología','#8070ac'],['urg','Urgencias','#b77c42'],['gas','Gastroenterología','#5c82a3'],['nut','Nutrición','#658e65'],['psi','Psiquiatría','#b87a9d']].map(([id,name,color])=>({id,name,color}));s.profile.home27={...s.profile.home27,pet:false};window.__test.go('home')}""")
    assert q.locator('.k2810-home-section').evaluate_all("els=>els.slice(0,3).map(x=>x.dataset.flexSection)")==['day','progress','books']
    q.locator('[data-action=k27-home-settings]').click();q.locator('.hw-catalog').wait_for();q.locator('[name=tasks]').check();q.locator('[name=flash]').check();q.locator('[name=focus]').check();q.locator('[name=exam]').check()
    q.locator('[name=hw-width-tasks]').select_option('half');q.locator('[name=hw-height-tasks]').select_option('tall');q.locator('[name=hw-width-flash]').select_option('half');q.locator('[name=hw-height-flash]').select_option('medium');q.locator('[name=hw-width-focus]').select_option('full');q.locator('[name=hw-width-exam]').select_option('half');q.locator('[data-hw-key=flash] [data-hw-move=up]').click();q.locator('[data-hw-key=flash] [data-hw-move=up]').click()
    q.locator('#dialog-form button[type=submit]').click();q.locator('[data-flex-widget=tasks].hw-height-tall').wait_for();assert q.locator('[data-flex-widget]').evaluate_all('els=>els.map(x=>x.dataset.flexWidget)')==['flash','tasks','focus','exam'];assert q.locator('[data-flex-widget=tasks]').bounding_box()['height']>=300;assert q.locator('[data-flex-widget=focus]').bounding_box()['width']>q.locator('[data-flex-widget=tasks]').bounding_box()['width']*1.8
    q.locator('[data-flex-widget=flash]').hover();q.locator('[data-flex-widget=flash] .k2810-handle').drag_to(q.locator('[data-flex-widget=tasks]'));q.wait_for_timeout(150);assert q.locator('[data-flex-widget]').evaluate_all('els=>els.map(x=>x.dataset.flexWidget)')==['tasks','flash','focus','exam'];q.locator('[data-flex-widget=tasks]').hover();q.locator('[data-flex-widget=tasks] .k2810-handle').drag_to(q.locator('[data-flex-widget=flash]'));q.wait_for_timeout(150);assert q.locator('[data-flex-widget]').evaluate_all('els=>els.map(x=>x.dataset.flexWidget)')==['flash','tasks','focus','exam'];
    q.locator('[data-flex-section=day]').hover();q.locator('[data-flex-section=day] [data-action=hw-size]').click();q.locator('[name=hw-width-day]').select_option('full');q.locator('#dialog-form button[type=submit]').click();q.locator('[data-flex-section=day].hw-width-full').wait_for();assert q.locator('[data-flex-section=day]').bounding_box()['width']>q.locator('[data-flex-section=progress]').bounding_box()['width']*1.8;q.locator('[data-flex-section=day]').hover();q.locator('[data-flex-section=day] [data-action=hw-size]').click();q.locator('[name=hw-width-day]').select_option('half');q.locator('#dialog-form button[type=submit]').click();q.locator('[data-flex-section=day].hw-width-half').wait_for()
    q.mouse.move(1100,20);q.wait_for_timeout(150);q.screenshot(path='/mnt/data/Kundari-v0.28.11-Widgets-Inicio.png',full_page=True)
    q.locator('[data-action=k27-home-settings]').click();q.locator('.hw-catalog').scroll_into_view_if_needed();q.screenshot(path='/mnt/data/Kundari-v0.28.11-Widgets-Catalogo.png');q.locator('[name=exam]').uncheck();q.locator('#dialog-form button[type=submit]').click();q.wait_for_timeout(150);assert q.locator('[data-flex-widget=exam]').count()==0
    saved=q.evaluate('window.__snapshot');assert saved['profile']['home27']['widgetSizes']['tasks']=={'width':'half','height':'tall'};q2=b.new_page(viewport={'width':390,'height':844});q2.on('pageerror',lambda e:errors.append(str(e)));setup(q2,saved);q2.locator('[data-flex-widget=tasks].hw-height-tall').wait_for();assert q2.evaluate('document.documentElement.scrollWidth <= innerWidth+2');assert q2.locator('[data-flex-widget=exam]').count()==0;assert not errors,errors
    print('PASS: protected home order, catalog, visibility, per-widget dimensions, contextual resize, ordering, simulated persistence and mobile');b.close()
