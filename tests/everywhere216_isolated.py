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
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,commitEditor,action,sanitize,k216InsertBlock};'
    q.evaluate("""saved=>{window.__snapshot=saved;window.__requests=[];window.fetch=async(url,opts)=>{if(url.endsWith('/status'))return new Response(JSON.stringify({configured:true,model:'modelo-prueba'}));const body=JSON.parse(opts.body);window.__requests.push(body);return new Response(JSON.stringify({text:'Texto revisado',truncated:false}));};window.__local=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>window.__local.get(k)??null,setItem:(k,v)=>window.__local.set(k,v),removeItem:k=>window.__local.delete(k)}})}""",saved)
    q.evaluate('(async()=>{'+code+'})()')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);q=b.new_page(viewport={'width':1440,'height':1000});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));setup(q)
    q.locator('[data-action="onboard-finish"]').click();q.locator('.k16-book-item').wait_for();assert q.locator('.k16-book-item').count()==1;assert q.locator('.k16-book.k16-plain').count()==1
    q.evaluate("""()=>{const s=window.__test.getState();for(const [id,name,color] of [['card','Cardiología','#803741'],['neuro','Neurología','#80669a'],['urg','Urgencias','#c98b55']])s.folders.push({id,name,color});for(let i=0;i<5;i++)s.notes.push({id:'n'+i,title:['Insuficiencia cardíaca','Pares craneales','Gasometrías','Trastornos del ánimo','Otro'][i],folder:['card','neuro','urg','card','neuro'][i],html:'<p>Texto original con cifras.</p><p>No cambiar este párrafo.</p>',mode:'continuous',updated:Date.now()+i});window.__test.go('home')}""")
    assert q.locator('.k216-home .recent-row').count()==4;assert q.locator('.k16-book.k16-plain').count()==4
    q.screenshot(path='/mnt/data/Kundari-v0.21.6-inicio.png');q.evaluate("window.__test.openNote('n0')");q.locator('[data-action="k216-requirements"]').click();q.locator('textarea[name="rules"]').fill('No cambiar cifras');q.locator('#dialog-form button[type=submit]').click()
    q.evaluate("""()=>{const p=document.querySelector('#editor p');const r=document.createRange();r.setStart(p.firstChild,0);r.setEnd(p.firstChild,14);const s=getSelection();s.removeAllRanges();s.addRange(r)}""")
    q.locator('#k216-selection-menu').wait_for();q.locator('#k216-selection-menu [data-id="correct"]').count() # visible primary actions, other actions in Más
    q.locator('#k216-selection-menu [data-id="rewrite"]').click();q.locator('#k216-context-mode').wait_for();assert q.locator('#k216-context-mode').input_value()=='selection';q.get_by_text('● modelo-prueba').wait_for();q.locator('#kpi-form button[type=submit]').click();q.get_by_text('Texto revisado',exact=True).wait_for();assert q.evaluate('window.__requests[0].intent.source')=='Texto original';assert q.evaluate('window.__requests[0].intent.requirements')==['No cambiar cifras']
    q.screenshot(path='/mnt/data/Kundari-v0.21.6-chat.png');q.on('dialog',lambda d:d.accept());q.locator('[data-kp="replace-response"]').click();assert 'Texto revisado con cifras.' in q.locator('#editor').inner_text();assert 'No cambiar este párrafo.' in q.locator('#editor').inner_text();assert q.evaluate("window.__test.getState().notes.find(n=>n.id==='n0').wordVersions.length")==1
    q.evaluate("window.__test.go('audio')");assert q.get_by_text('Texto revisado',exact=True).is_visible();q.evaluate("window.__test.go('kairumi')");assert q.locator('#kairumi-center #k216-chat-root').count()==1;assert q.get_by_text('Texto revisado',exact=True).is_visible();q.evaluate("window.__test.openNote('n0')");q.locator('#k216-dock [data-action="k216-toggle"]').click()
    q.locator('[data-action="k216-blocks"]').click();q.locator('#dialog-form button[type=submit]').click();card=q.locator('#editor .k216-block');card.wait_for();assert card.locator('output').inner_text().strip()=='50';card.locator('input').first.fill('20');assert card.locator('output').inner_text().strip()=='100'
    q.screenshot(path='/mnt/data/Kundari-v0.21.6-bloque.png');q.locator('#note-mode').select_option('vertical');assert q.locator('#editor .k216-block').count()==1;assert q.locator('#editor .k216-block output').inner_text().strip()=='50';assert 'data-k-block' in q.evaluate("window.__test.getState().notes.find(n=>n.id==='n0').html")
    q.emulate_media(media='print');assert q.locator('#editor .k216-block .live').is_hidden();q.emulate_media(media='screen');assert not errors,errors
    print('PASS: fresh workspace, four recent notes, solid covers, contextual chat, requirements, shared navigation, replacement and snapshot, live block, persistence, print. Simulated storage and Ollama.');b.close()
