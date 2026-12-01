"""First Experience UI with mock storage; actual UI modules."""
from pathlib import Path
import re, json, base64, io, zipfile, xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'public'
modules=['first-experience','audio-learning-model','audio-learning','learning-model','learning','market-model','market','academic-model','academic','personalization','study-model','study-center','audio-model','audio-studio','ink-model','ink-studio','craft-tools','free-canvas','word-tools','billing','library-model','library','creative','fonts','reliability','model','editor-tools','docx-export','document-exchange','print-preview','ferret-rig','animal-rigs','ferret-sprites','chameleon-sprites','raccoon-sprites','cerberus-sprites','pet-motion','kairumi-model','kairumi','kairumi-intent','interactive-blocks','kairumi-core','kairumi-personal']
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
    for path,mime in [('assets/books.svg','image/svg+xml'),('assets/logo-referencia.png','image/png'),('assets/icon-192.png','image/png')]:
        app=app.replace(path,'data:'+mime+';base64,'+base64.b64encode((root/path).read_bytes()).decode())
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,commitEditor,action,sanitize};'
    q.evaluate("""saved=>{window.__snapshot=saved;window.__local=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>window.__local.get(k)??null,setItem:(k,v)=>window.__local.set(k,v),removeItem:k=>window.__local.delete(k)}})}""",saved)
    q.evaluate('(async()=>{'+code+'})()')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
    q=b.new_page(viewport={'width':1440,'height':1000});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));setup(q)
    q.locator('[data-action="onboard-finish"]').click();q.locator('.k16-book-item').wait_for()
    q.evaluate("""()=>{const s=window.__test.getState();s.notes.push({id:'test-note',title:'Cardiología · repaso',folder:'',html:'<h1>Insuficiencia cardíaca</h1><p>Definición clínica.</p><div class="note-page-break"><br></div><h2>Tratamiento</h2><p>Seguimiento.</p>',mode:'continuous',updated:Date.now()});s.audio.push({id:'sample-audio',name:'Explicación del profesor.wav',duration:20,size:44,type:'audio/wav',created:Date.now()});window.__test.openNote('test-note')}""")
    q.locator('#note-mode').select_option('vertical');assert q.locator('dialog[open]').count()==0;assert q.locator('.k215-sheet').count()==2
    q.locator('.k215-sheet').first.locator('p').click();q.keyboard.press('End');q.keyboard.type(' Texto nuevo.');assert 'Texto nuevo' in q.evaluate('window.__test.getState().notes.find(n=>n.id==="test-note").html')
    q.locator('[data-action="k215-add-sheet"]').first.click();assert q.locator('.k215-sheet').count()==3
    q.keyboard.type('Tercera hoja');assert 'Tercera hoja' in q.evaluate('window.__test.getState().notes.find(n=>n.id==="test-note").html')
    q.locator('#note-mode').select_option('paged');assert 'Tercera hoja' in q.locator('#editor').inner_text();q.locator('#note-mode').select_option('continuous');assert 'Texto nuevo' in q.locator('#editor').inner_text();q.locator('#note-mode').select_option('vertical');assert q.locator('.k215-sheet').count()==3
    q.locator('.k215-sheet').first.locator('p').click();q.keyboard.press('End');q.locator('[data-action="k215-insert-audio"]').first.click();q.locator('[data-action="k215-audio-use"]').click();assert q.locator('#editor .k215-audio-card').count()==1
    html=q.evaluate('window.__test.getState().notes.find(n=>n.id==="test-note").html');assert 'data-k-audio="sample-audio"' in html and 'contenteditable="false"' in html;assert 'k215-sheet' not in html
    q.locator('#editor .k215-audio-card a').click();q.locator('#editor .k215-audio-card audio').wait_for();q.evaluate('window.__test.commitEditor()');assert '<audio' not in q.evaluate('window.__test.getState().notes.find(n=>n.id==="test-note").html')
    q.emulate_media(media='print');assert q.locator('#editor .k215-audio-card audio').evaluate('(e)=>getComputedStyle(e).display')=='none';q.emulate_media(media='screen')
    q.locator('[data-action="creative-paper"]').first.click();assert q.locator('.k215-swatch').count()>=12;q.locator('.k215-swatch[data-id="#487eb0"]').click();q.locator('#dialog-form button[type="submit"]').click();assert q.evaluate('window.__test.getState().notes.find(n=>n.id==="test-note").appearance.accent')=='#487eb0'
    q.locator('[data-action="tools-group"][data-id="2"]').click();q.screenshot(path='/mnt/data/Kundari-v0.21.5-editor.png');q.locator('[data-action="tools-side"]').click();q.screenshot(path='/mnt/data/Kundari-v0.21.5-lateral.png');q.locator('[data-action="creative-paper"]').first.click();q.screenshot(path='/mnt/data/Kundari-v0.21.5-paleta.png');q.locator('dialog [data-action="close"]').click()
    q.locator('#note-mode').select_option('continuous');q.locator('#note-mode').select_option('vertical');assert q.locator('#editor .k215-audio-card').count()==1
    assert not errors,errors
    print('Editor integrated, three views, add sheet, note storage, audio card, static print, accents, side/top: PASS');b.close()
