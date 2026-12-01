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
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);q=b.new_page(viewport={'width':1440,'height':1000});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.on('dialog',lambda d:d.accept());setup(q)
    q.locator('[data-action="onboard-finish"]').click();q.locator('.k16-book-item').wait_for();assert q.locator('.k16-book-item').count()==1
    # Synthetic notebooks, including a long title, existing outline icon and nested subnotebooks.
    q.evaluate("""()=>{const s=window.__test.getState();const f=(id,name,color,symbol,parentId='')=>({id,name,color,parentId,bookCover:{color,spine:color,pattern:'plain',symbol}});s.folders.push(f('card','Cardiología','#963c49','line-pulse'),f('neuro','Neurología','#80669a','🧠'),f('urg','Urgencias','#b46b32','line-cross'),f('gastro','Gastroenterología','#527fa8','line-stethoscope'),f('nut','Nutrición','#79956b','line-leaf'),f('ecg','Electrocardiografía','#963c49','line-heart','card'),f('arr','Arritmias','#963c49','line-pulse','card'),f('tach','Taquiarritmias y electrofisiología','#963c49','line-heart','arr'));s.profile.shelf27=['card','arr'];window.__test.go('notes')}""")
    q.locator('.k27-shelf').get_by_text('Taquiarritmias y electrofisiología',exact=True).wait_for();assert q.locator('.k16-book-item').count()==6
    q.locator('[data-action=k271-view][data-id=list]').click();assert q.locator('.k271-list .k16-book-item').count()==6
    q.locator('[data-action=k271-view][data-id=grid]').click();assert q.locator('.k271-list').count()==0
    q.locator('.k27-book-link[data-id=ecg]').click();q.locator('h1').get_by_text('Electrocardiografía',exact=True).wait_for();q.evaluate("window.__test.action('new-note')");q.locator('#editor').fill('Texto conservado sin recargar el editor');q.evaluate("window.__editorNode=document.querySelector('#editor')");q.locator('.k282-all-books summary').first.click();q.locator('.k27-expand[data-id=card]').click();assert q.evaluate("document.querySelector('#editor')===window.__editorNode");assert 'Texto conservado' in q.locator('#editor').inner_text();q.locator('.k27-expand[data-id=card]').click();q.evaluate('window.__test.commitEditor()');assert 'Texto conservado' in q.evaluate('window.__test.getState().notes.at(-1).html')
    q.evaluate("window.__test.go('notes')");q.locator('[data-action=go][data-id=notes]').first.click();q.locator('.k271-view-controls').wait_for();q.evaluate("document.querySelector('.sidebar').scrollTop=0");q.wait_for_timeout(250);q.screenshot(path='/mnt/data/Kundari-v0.28.2-regression-cuadernos.png')
    q.locator('.k271-sidebar-size summary').click();q.locator('#k271-width').fill('300');q.locator('#k271-width').dispatch_event('change');assert q.evaluate('window.__test.getState().profile.sidebarWidth271')==300;assert round(q.locator('.sidebar').bounding_box()['width'])==300
    q.locator('.k271-sidebar-size summary').click();q.evaluate("window.__test.go('kairumi')");assert q.locator('img.k25-mark').count()>0;assert q.locator('img.k25-mark').first.get_attribute('src').startswith('data:image/svg+xml');q.evaluate("document.querySelector('.sidebar').scrollTop=0");q.wait_for_timeout(250);q.screenshot(path='/mnt/data/Kundari-v0.28.2-regression-chat.png')
    q.set_viewport_size({'width':390,'height':844});q.evaluate("window.__test.go('home')");q.locator('[data-action=menu]').first.click();q.locator('.sidebar.open').wait_for();assert q.locator('.sidebar.open').bounding_box()['width']<=390;assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1');q.wait_for_timeout(250);q.screenshot(path='/mnt/data/Kundari-v0.28.2-regression-movil.png')
    assert not errors,errors
    print('PASS: logo, árbol, subcuadernos, vista lista y portadas, ancho persistente, editor no remontado, móvil. Almacenamiento simulado.');b.close()
