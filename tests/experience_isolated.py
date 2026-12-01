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
    q.set_content('<style>'+ (root/'styles.css').read_text().replace('assets/composition-pattern.svg','data:image/svg+xml;base64,'+base64.b64encode((root/'assets/composition-pattern.svg').read_bytes()).decode())+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>')
    code='const modules={};\n'+'\n'.join('modules['+json.dumps(n)+']=(()=>{'+bundle(n)+'})();' for n in modules)
    code+='\nmodules.storage={load:async()=>null,save:async v=>{window.__snapshot=structuredClone(v)},putBlob:async()=>{},getBlob:async()=>null,delBlob:async()=>{},replaceAll:async()=>{}};'
    app=(root/'app.js').read_text();app=re.sub(r"import\s*\{([^}]+)\}\s*from\s*'\./([^']+)\.js';",lambda m:'const {'+m[1]+'}=modules['+json.dumps(m[2])+'];',app)
    # about:blank has no service worker access; do not invoke registration in this harness.
    app=app.replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
    app+='\n'+(root.parent/'tests'/'demo-fixture.js').read_text().replace('if(state.notes.length||state.folders.length){toast(\'El ejemplo solo se carga en un espacio vacío.\');return;}','state.notes=[];state.folders=[];state.profile.pet=\'Hurón\';state.profile.marketExamples=true;')+'\nwindow.__loadFixture=loadDemo;'
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,measurePages,buildDocx,pageLayout,getNote:note,commitEditor};'
    q.evaluate('(async()=>{'+code+'})()')
    q.locator('[data-action="onboard-finish"]').click();q.evaluate('window.__loadFixture()')
    q.locator('.nav [data-id="notes"]').click()
    assert q.locator('.k16-book').count()==7
    # Generate recent notes for a realistic test and verify the cap.
    q.evaluate("""()=>{let s=window.__test.getState();s.profile.pet='Sin mascota';for(let i=0;i<6;i++)s.notes.push({id:'test-'+i,title:'Apunte '+i,folder:s.folders[i].id,html:'<p>Contenido de prueba</p>',updated:Date.now()+i,mode:'continuous'});window.__test.go('notes')}""")
    assert q.locator('.recent-row').count()==4
    q.locator('#search-notes').fill('Apunte 0');assert q.locator('#note-results .note-card').count()==1;q.locator('#search-notes').fill('');assert q.locator('.recent-row').count()==4
    q.locator('.k16-book-edit').first.click();q.locator('[name="spine"]').fill('#345678');q.locator('[name="color"]').fill('#292524');q.locator('#dialog-form button[type="submit"]').click();q.wait_for_function("window.__test.getState().folders[0].bookCover.spine==='#345678'")
    q.locator('.k16-heading [data-action="add-folder"]').click();q.locator('#k16-career').select_option('Ingeniería');q.get_by_role('button',name='Programación',exact=True).click();q.locator('[name="spine"]').fill('#49775a');q.locator('#dialog-form button[type="submit"]').click();q.wait_for_function("window.__test.getState().folders.length===8");q.wait_for_function("document.querySelectorAll('.k16-shelf .k16-book').length===8 && !document.querySelector('#modal').open")
    # Resolve screenshot local image assets.
    import mimetypes
    for im in q.locator('img[src^="assets/"]').element_handles():
        f=root/im.get_attribute('src')
        if f.is_file():im.evaluate('(e,u)=>e.src=u','data:'+(mimetypes.guess_type(f)[0] or 'image/png')+';base64,'+base64.b64encode(f.read_bytes()).decode())

    q.locator('.recent-row').first.click();ed=q.locator('#editor');ed.fill('Texto de prueba');q.locator('[data-action="tools-group"][data-id="2"]').click()
    q.locator('[data-action="k16-card"]').click();q.locator('[name="title"]').fill('Concepto clave');q.locator('[name="body"]').fill('Contenido');q.locator('#dialog-form button[type="submit"]').click();assert ed.locator('.k16-card').count()==1
    q.locator('[data-action="k16-page"]').click();q.locator('[name="title"]').fill('Subpágina de prueba');q.locator('#dialog-form button[type="submit"]').click();assert ed.locator('.k16-page-card').count()==1
    q.locator('[data-action="k16-columns"]').click();q.locator('[name="layout"]').select_option('70');q.locator('#dialog-form button[type="submit"]').click();assert ed.locator('.k16-cols-70 .k16-col').count()==2
    q.locator('[data-action="k16-guide"]').click();q.locator('[name="enabled"]').check();q.locator('[name="step"]').fill('32');q.locator('#dialog-form button[type="submit"]').click();assert q.evaluate('window.__test.getNote().guide.step')==32
    q.locator('.editor-tabs [data-action="pro-vertical"]').click();q.wait_for_function("!document.querySelector('#pro-save').disabled");q.locator('[data-action="k16-page-direction"][data-id="horizontal"]').click();assert q.locator('#kp-pages').get_attribute('data-direction')=='horizontal';q.locator('[data-action="k16-page-fit"]').click();q.locator('[data-action="pro-vertical-add"]').click();q.locator('.kp-content').last.fill('Hoja añadida');q.locator('[data-action="pro-vertical-save"]').click();assert 'Hoja añadida' in ed.inner_text()
    ed.locator('.k16-page-card a').click();assert q.locator('#note-title').input_value()=='Subpágina de prueba';assert q.locator('.k16-tab').count()>=2
    q.keyboard.press('Control+k');q.locator('#k16-global-query').fill('Apunte 0');q.locator('#k16-global-results [data-action="search-open"]').first.click();assert q.locator('#note-title').input_value()=='Apunte 0'
    q.locator('.editor-tabs [data-action="k16-split"]').click();q.locator('[name="note"]').select_option('test-1');q.locator('#dialog-form button[type="submit"]').click();assert q.locator('.k16-split-pane').count()==1;q.locator('[data-action="k16-split-close"]').click()
    q.locator('.nav [data-id="workspace"]').click();q.locator('[data-action="board-add"]').click();q.locator('[name="title"]').fill('Estudiar');q.locator('#dialog-form button[type="submit"]').click();q.locator('[data-action="board-move"][data-status="doing"]').click();assert q.evaluate('window.__test.getState().workspaceItems[0].status')=='doing';q.locator('[data-action="board-view"][data-id="table"]').click();assert 'Estudiar' in q.locator('.k16-db').inner_text()
    q.locator('.nav [data-id="notes"]').click();q.set_viewport_size({'width':390,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+3')
    assert not errors,errors
    print('Experience 0.16 PASS: portadas, recientes, búsqueda, Cards, Pages, columnas, hojas, pestañas, lectura dividida y Kanban.')
    b.close()
