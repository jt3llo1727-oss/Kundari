"""First Experience UI with mock storage; actual UI modules."""
from pathlib import Path
import re, json, base64, io, zipfile, xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'public'
modules=['kiremi-widget','kairumi-experience','connect-model','connect','first-experience','audio-learning-model','audio-learning','learning-model','learning','market-model','market','academic-model','workspace27','academic','personalization','study-model','study-center','audio-model','audio-studio','ink-model','ink-studio','craft-tools','free-canvas','word-tools','billing','library-model','library','creative','fonts','reliability','model','editor-tools','docx-export','document-exchange','print-preview','ferret-rig','animal-rigs','ferret-sprites','chameleon-sprites','raccoon-sprites','cerberus-sprites','pet-motion','kairumi-model','kairumi','kairumi-intent','interactive-blocks','kairumi-core','kairumi-personal']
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
    q.evaluate("window.__test.go('home')");q.screenshot(path='/tmp/Kundari-v0.28.1-regression-inicio.png')
    q.evaluate("window.__test.action('new-note')");q.locator('#note-title').fill('Cuaderno de prueba');q.locator('#editor').fill('Contenido que debe conservarse');q.evaluate('window.__test.commitEditor()')
    q.locator('[data-k281-action=more]').click();q.locator('[data-action=k26-mode][data-id=simple]').click();assert q.locator('.tool-categories').is_hidden();assert q.locator('.k26-favs').is_visible();assert 'Contenido que debe conservarse' in q.locator('#editor').inner_text()
    q.locator('[data-action=k26-mode][data-id=advanced]').click();q.locator('[data-action=tools-group][data-id="2"]').click();assert q.locator('.ribbon [data-action=k16-page]').is_visible()
    q.locator('.ribbon [data-action=k16-page]').click();q.locator('#dialog-form [name=title]').fill('Tema uno');q.locator('#dialog-form [name=body]').fill('Texto de la subpágina');q.locator('#dialog-form button[type=submit]').click();q.locator('#editor .k16-page-card a').wait_for();assert 'Contenido que debe conservarse' in q.locator('#editor').inner_text()
    parent=q.evaluate("window.__test.getState().notes.find(n=>n.title==='Cuaderno de prueba').id")
    child=q.evaluate("window.__test.getState().notes.find(n=>n.title==='Tema uno')")
    assert child['parentId']==parent and 'Texto de la subpágina' in child['html']
    q.locator('#editor .k16-page-card a').click();q.locator('.k26-crumb').get_by_text('Cuaderno de prueba').wait_for();q.locator('.k26-crumb [data-action=open-note]').click();q.locator('#editor .k16-page-card').wait_for()
    q.locator('.ribbon [data-action=k26-collection]').click();q.locator('#dialog-form [name=title]').fill('Temas vinculados');q.locator('#dialog-form [name=pages][value="'+child['id']+'"]').check();q.locator('#dialog-form button[type=submit]').click();q.locator('.k26-collection-cards').wait_for();assert q.locator('.k26-collection a').inner_text()=='Tema uno'
    q.locator('.k26-collection h3').click();q.locator('.k26-context [data-action=k26-collection]').click();q.locator('#dialog-form [name=view]').select_option('table');q.locator('#dialog-form button[type=submit]').click();q.locator('.k26-collection-table').wait_for();assert q.locator('.k26-collection').count()==1
    q.locator('[data-action=k26-favorites]').click();q.locator('[data-add="k26-collection"]').click();q.locator('[data-action=k26-save-favs]').click();assert q.locator('.k26-favs [data-action=k26-collection]').is_visible()
    q.locator('.k281-workspace-options summary').click();q.locator('[data-action=tools-top]').click();q.screenshot(path='/tmp/Kundari-v0.28.1-regression-editor.png');q.locator('[data-action=tools-side]').click();q.screenshot(path='/tmp/Kundari-v0.28.1-regression-lateral.png');assert q.locator('.ribbon [data-action=k16-page]').is_visible()
    q.evaluate("window.__test.action('pro-vertical')");q.locator('#editor.k215-vertical-editor').wait_for();assert q.locator('.k26-collection-table').count()==1;assert 'Contenido que debe conservarse' in q.locator('#editor').inner_text()
    q.locator('.k26-crumb [data-action=k26-pages]').click();q.locator('.k26-tree').get_by_text('Tema uno').wait_for();q.locator('#modal [data-action=close]').click()
    q.evaluate("window.__test.go('home')");assert q.locator('.k26-nav-group').count()==2
    for route in ['notes','library','audio','workspace','study','learning','agenda','focus','design','market','connect','kairumi','pet','help','settings','billing']:
        q.evaluate('(route)=>window.__test.go(route)',route);assert q.locator('.main').is_visible(),route
    assert not errors,errors
    q.set_viewport_size({'width':390,'height':844});q.evaluate('(id)=>window.__test.openNote(id)',parent);assert q.locator('#editor').is_visible();assert q.locator('.k26-favs').is_visible();assert not errors,errors
    print('PASS: modos, favoritos, páginas anidadas, colección editable, conservación de texto, cambio de vista, navegación de módulos y móvil. Almacenamiento y servidor simulados.');b.close()
