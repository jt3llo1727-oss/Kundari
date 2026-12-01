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
    q.locator('[data-action="onboard-finish"]').click();q.evaluate('window.__loadFixture()');q.evaluate('window.__test.go("study")')
    q.on('dialog', lambda d:d.accept())
    q.locator('.sc-nav [data-sc="tab"][data-key="cards"]').click()
    q.locator('[data-sc="card-edit"]').first.click()
    q.locator('[name="front"]').fill('Pregunta de repaso')
    q.locator('[name="back"]').fill('Respuesta de repaso')
    q.locator('[name="subject"]').fill('Cardiología')
    q.locator('[name="noteId"]').select_option(index=1)
    q.get_by_role('button',name='Guardar tarjeta').click()
    q.locator('[data-sc="reveal"]').click();assert 'Respuesta de repaso' in q.locator('.sc-flash').inner_text()
    q.locator('[data-sc="grade"][data-key="good"]').click()
    assert q.evaluate('window.__test.getState().cards[0].days')==1
    assert q.evaluate('window.__test.getState().studyData.reviews.length')==1
    q.locator('.sc-nav [data-sc="tab"][data-key="bank"]').click()
    q.locator('[data-sc="question-edit"]').first.click()
    q.locator('[name="subject"]').fill('Cardiología')
    q.locator('[name="prompt"]').fill('Elige la opción B')
    q.locator('[name="options"]').fill('Opción A\nOpción B\nOpción C')
    q.locator('[name="correct"]').fill('2')
    q.locator('[name="explanation"]').fill('Explicación de ejemplo')
    q.get_by_role('button',name='Guardar pregunta').click()
    q.locator('[data-sc="question-edit"]').first.click()
    q.locator('[name="kind"]').select_option('case')
    q.locator('[name="subject"]').fill('Cardiología')
    q.locator('[name="context"]').fill('Caso de práctica creado por la usuaria')
    q.locator('[name="prompt"]').fill('Describe tu razonamiento')
    q.locator('[name="answer"]').fill('Modelo de respuesta')
    q.get_by_role('button',name='Guardar pregunta').click()
    q.locator('.sc-nav [data-sc="tab"][data-key="exam"]').click()
    q.locator('[name="minutes"]').fill('5');q.get_by_role('button',name='Comenzar examen').click()
    for i in range(2):
        if q.locator('#sc-exam-answer').count():q.locator('#sc-exam-answer').fill('Mi razonamiento')
        else:q.locator('[data-sc="answer"]').filter(has_text='Opción A').click()
        if i==0:q.locator('[data-sc="exam-next"]').click()
    q.evaluate('window.__test.go("home");window.__test.go("study")')
    q.locator('.sc-nav [data-sc="tab"][data-key="exam"]').click()
    q.locator('[data-sc="exam-submit"]').click()
    q.locator('[data-sc="manual-yes"]').click();q.locator('[data-sc="exam-finish"]').click()
    assert '1 / 2 correctas' in q.locator('#study-center').inner_text()
    q.locator('.sc-nav [data-sc="tab"][data-key="errors"]').click();assert 'Registro de errores · 1' in q.locator('#study-center').inner_text()
    q.locator('[data-sc="errors-exam"]').click();q.locator('[data-sc="answer"]').filter(has_text='Opción B').click();q.locator('[data-sc="exam-submit"]').click();q.locator('[data-sc="exam-finish"]').click()
    q.locator('.sc-nav [data-sc="tab"][data-key="errors"]').click();assert 'Registro de errores · 0' in q.locator('#study-center').inner_text()
    q.locator('.sc-nav [data-sc="tab"][data-key="overview"]').click();q.wait_for_timeout(500)
    q.locator('#toast').evaluate("el=>el.classList.remove('show')")
    for im in q.locator('img[src^="assets/"]').element_handles():
        f=root/im.get_attribute('src')
        if f.is_file():im.evaluate('(e,u)=>e.src=u','data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode())

    q.set_viewport_size({'width':390,'height':844});q.wait_for_timeout(150);assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
    assert q.evaluate('window.__snapshot.studyData.attempts.length')==2
    assert not errors,errors
    print('PASS: tarjetas, programación, banco, examen mixto, autoevaluación, reanudación, errores, estadísticas y ancho móvil.')
    b.close()
