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
    code+='\nmodules.storage={load:async()=>structuredClone(window.__snapshot),save:async v=>{window.__snapshot=structuredClone(v)},putBlob:async()=>{},getBlob:async()=>null,delBlob:async()=>{},replaceAll:async v=>{window.__snapshot=structuredClone(v)}};'
    app=(root/'app.js').read_text();app=re.sub(r"import\s*\{([^}]+)\}\s*from\s*'\./([^']+)\.js';",lambda m:'const {'+m[1]+'}=modules['+json.dumps(m[2])+'];',app)
    app=app.replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
    # Inline the official static assets for screenshots only, since HTTP navigation is blocked here.
    for path,mime in [('assets/books.svg','image/svg+xml'),('assets/logo-referencia.png','image/png'),('assets/icon-192.png','image/png')]:
        app=app.replace(path,'data:'+mime+';base64,'+base64.b64encode((root/path).read_bytes()).decode())
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,commitEditor};'
    q.evaluate("""saved=>{window.__snapshot=saved;window.__local=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>window.__local.get(k)??null,setItem:(k,v)=>window.__local.set(k,v),removeItem:k=>window.__local.delete(k)}})}""",saved)
    q.evaluate('(async()=>{'+code+'})()')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
    q=b.new_page(viewport={'width':1440,'height':1000});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));setup(q)
    q.get_by_text('Un espacio para tu mente.',exact=True).wait_for();s=q.evaluate('window.__snapshot');assert len(s['folders'])==len(s['notes'])==1;assert s['profile']['pet']=='Sin mascota';assert not s['profile']['onboarded']
    q.screenshot(path='/mnt/data/Kundari-v0.21.4-bienvenida.png');q.locator('[data-action="onboard-next"]').click();q.locator('[data-action="onboard-next"]').click();q.get_by_text('Conoce a Kiremi.',exact=True).wait_for();q.locator('[data-action="onboard-next"]').click();q.get_by_text('Todo listo para empezar.',exact=True).wait_for();q.locator('[data-action="onboard-enter"]').click();q.locator('.k16-book-item').wait_for();assert q.locator('.k16-book-item').count()==1;assert q.locator('[data-action="demo"]').count()==0
    q.screenshot(path='/mnt/data/Kundari-v0.21.4-inicio.png');q.locator('.nav [data-id="help"]').click();q.locator('.k214-lesson').first.wait_for();assert q.locator('.k214-lesson').count()==12;q.screenshot(path='/mnt/data/Kundari-v0.21.4-ayuda.png');q.locator('#k214-help-search').fill('podcast');assert q.locator('.k214-lesson').count()==1;q.locator('#k214-help-search').fill('');q.locator('[data-action="restart-onboard"]').click();q.locator('[data-action="onboard-finish"]').click();q.locator('.k214-help-hero').wait_for();assert q.evaluate('window.__snapshot.notes[0].id')==s['notes'][0]['id']
    q.locator('.k214-help-hero [data-action="open-note"]').click();q.locator('#editor').wait_for();assert 'Conoce a Kairumi' in q.locator('#editor').inner_text();assert q.locator('#editor table').count()==12
    q.on('dialog',lambda d:d.accept());q.locator('[data-action="delete-note"]').first.click();q.locator('#search-notes').wait_for();q.wait_for_function('window.__snapshot.notes.length===0');deleted=q.evaluate('window.__snapshot');q.close()
    q=b.new_page(viewport={'width':1440,'height':1000});q.on('pageerror',lambda e:errors.append(str(e)));setup(q,deleted);q.locator('.k16-book-item').wait_for();assert len(q.evaluate('window.__snapshot.notes'))==0;q.locator('.nav [data-id="help"]').click();assert q.locator('.k214-lesson').count()==12;q.close()
    old={'version':1,'profile':{'name':'Anterior','role':'Estudiante','theme':'sage','pet':'Sin mascota','onboarded':True},'folders':[{'id':'old-folder','name':'Materia existente'}],'notes':[{'id':'old-note','title':'Contenido existente','folder':'old-folder','html':'<p>Mi texto</p>','mode':'continuous','updated':123,'favorite':True}],'tasks':[{'id':'old-task','title':'Pendiente anterior','date':'2026-11-28'}],'cards':[{'id':'old-card','front':'Pregunta','back':'Respuesta'}],'files':[],'audio':[]}
    q=b.new_page(viewport={'width':1440,'height':1000});q.on('pageerror',lambda e:errors.append(str(e)));setup(q,old);q.get_by_text('Hola, Anterior.',exact=True).wait_for();assert all(q.evaluate('window.__test.getState()')[k]==v for k,v in old.items() if k!='profile');assert all(q.evaluate('window.__test.getState().profile')[k]==v for k,v in old['profile'].items());assert q.evaluate('window.__snapshot')==old;assert q.locator('.k16-book-item').count()==1;q.locator('.nav [data-id="help"]').click();assert q.locator('.k214-lesson').count()==12;q.close()
    m=b.new_page(viewport={'width':390,'height':844});m.on('pageerror',lambda e:errors.append(str(e)));setup(m);m.locator('[data-action="onboard-next"]').click();m.locator('[data-action="onboard-finish"]').click();m.locator('.k16-book-item').wait_for();assert len(m.evaluate('window.__snapshot.notes'))==1;assert m.evaluate('window.__snapshot.profile.onboarded');m.locator('[data-action="menu"]').click();m.locator('.nav [data-id="help"]').click();m.locator('.k214-lesson').first.wait_for();m.screenshot(path='/mnt/data/Kundari-v0.21.4-movil.png');assert m.evaluate('document.documentElement.scrollWidth<=window.innerWidth+2');assert not errors,errors
    print('PASS: clean first launch, optional onboarding, guide, search, replay, deletion/reopen, exact legacy data preservation, mobile. Mock storage, no real Safari or APIs.')
    b.close()
