"""Isolated browser DOM tests. Uses production JS/CSS, in-memory storage instead of IndexedDB.
Does not verify service-worker caching, native Safari or real storage."""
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
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
    q=b.new_page(viewport={'width':1440,'height':1000});q.set_default_timeout(5000)
    errors=[];q.on('pageerror',lambda e:errors.append(str(e)))
    q.set_content('<style>'+ (root/'styles.css').read_text()+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>')
    code='const modules={};\n'+'\n'.join('modules['+json.dumps(n)+']=(()=>{'+bundle(n)+'})();' for n in modules)
    code+='\nmodules.storage={load:async()=>null,save:async v=>{window.__snapshot=structuredClone(v)},putBlob:async(id,b)=>window.__blobs.set(id,b),getBlob:async id=>window.__blobs.get(id),delBlob:async()=>{},replaceAll:async()=>{}};'
    app=(root/'app.js').read_text();app=re.sub(r"import\s*\{([^}]+)\}\s*from\s*'\./([^']+)\.js';",lambda m:'const {'+m[1]+'}=modules['+json.dumps(m[2])+'];',app)
    # about:blank has no service worker access; do not invoke registration in this harness.
    app=app.replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
    app+='\n'+(root.parent/'tests'/'demo-fixture.js').read_text().replace('if(state.notes.length||state.folders.length){toast(\'El ejemplo solo se carga en un espacio vacío.\');return;}','state.notes=[];state.folders=[];state.profile.pet=\'Hurón\';state.profile.marketExamples=true;')+'\nwindow.__loadFixture=loadDemo;'
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,measurePages,buildDocx,pageLayout,getNote:note,commitEditor};'
    q.evaluate('window.__blobs=new Map()');q.evaluate('(async()=>{'+code+'})()')
    q.locator('[data-action="onboard-finish"]').click();q.evaluate('window.__loadFixture()');q.evaluate('window.__test.go("agenda")')
    q.on('dialog',lambda d:d.accept())
    def click(cmd,key=None):
        loc=q.locator(f'[data-ac="{cmd}"]'+(f'[data-key="{key}"]' if key is not None else ''));loc.first.click()
    def fill(name,value):q.locator(f'#ac-form [name="{name}"]').fill(value)
    def choose(name,value):q.locator(f'#ac-form [name="{name}"]').select_option(value)
    def save():q.locator('#ac-form button[type="submit"]').click()
    click('tab','terms');click('new-term');fill('name','Semestre de ejemplo');fill('start','2026-01-01');fill('end','2027-12-31');save()
    tid=q.evaluate('window.__test.getState().academic.terms[0].id');fid=q.evaluate('window.__test.getState().folders[1].id')
    click('tab','schedule');click('new-class');choose('subject',fid);choose('term',tid);choose('day','0');fill('start','08:00');fill('end','09:30');fill('room','Aula 4');save();assert 'Cardiología' in q.locator('.ac-class').inner_text()
    click('tab','tasks');click('new-task');fill('title','Examen de ejemplo');choose('kind','exam');choose('subject',fid);choose('term',tid);fill('date','2026-11-30');save();assert 'Examen de ejemplo' in q.locator('.ac-entry').inner_text()
    q.locator('[data-ac-done]').check();assert q.evaluate('window.__test.getState().tasks[0].done')
    click('edit-task');fill('title','Examen de Cardiología');save();assert 'Examen de Cardiología' in q.locator('.ac-entry').inner_text()
    click('tab','grades');click('new-grade');choose('subject',fid);choose('term',tid);fill('title','Parciales');fill('weight','70');fill('score','8');save()
    click('new-grade');choose('subject',fid);choose('term',tid);fill('title','Final');fill('weight','30');save();q.locator('#ac-subject').select_option(fid);assert '4.67 / 10' in q.locator('.ac-grade').inner_text()
    click('tab','calendar');assert q.locator('.ac-day').count()==42
    click('day','2026-11-30');assert 'Examen de Cardiología' in q.locator('.ac-entry').last.inner_text()
    click('tab','summary');q.locator('#ac-subject').select_option('');q.wait_for_timeout(100)
    # Screenshot of real isolated browser, with sample classes and events.
    click('tab','calendar');q.set_viewport_size({'width':1440,'height':1250})
    for im in q.locator('img[src^="assets/"]').element_handles():
        f=root/im.get_attribute('src')
        if f.is_file():
            import mimetypes
            im.evaluate('(e,u)=>e.src=u','data:'+(mimetypes.guess_type(f)[0] or 'image/png')+';base64,'+base64.b64encode(f.read_bytes()).decode())
    q.wait_for_timeout(3600);q.screenshot(path='/mnt/data/Kundari-v0.8-vista.png')
    q.set_viewport_size({'width':390,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
    q.evaluate('window.__test.go("home")');q.evaluate('window.__test.go("agenda")');click('tab','grades');assert 'Parciales' in q.locator('.ac-content').inner_text();assert not errors,errors
    print('PASS: semestre, clases, tareas, edición, calificaciones, calendario, reapertura y móvil.')
    b.close()
