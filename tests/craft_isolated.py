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
    code+='\nmodules.storage={load:async()=>null,save:async v=>{window.__snapshot=structuredClone(v)},putBlob:async()=>{},getBlob:async()=>null,delBlob:async()=>{},replaceAll:async()=>{}};'
    app=(root/'app.js').read_text();app=re.sub(r"import\s*\{([^}]+)\}\s*from\s*'\./([^']+)\.js';",lambda m:'const {'+m[1]+'}=modules['+json.dumps(m[2])+'];',app)
    # about:blank has no service worker access; do not invoke registration in this harness.
    app=app.replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
    app+='\n'+(root.parent/'tests'/'demo-fixture.js').read_text().replace('if(state.notes.length||state.folders.length){toast(\'El ejemplo solo se carga en un espacio vacío.\');return;}','state.notes=[];state.folders=[];state.profile.pet=\'Hurón\';state.profile.marketExamples=true;')+'\nwindow.__loadFixture=loadDemo;'
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,measurePages,buildDocx,pageLayout,getNote:note,commitEditor};'
    q.evaluate('(async()=>{'+code+'})()')
    q.locator('[data-action="onboard-finish"]').click();q.evaluate('window.__loadFixture()');q.locator('[data-action="open-note"]').first.click()
    ed=q.locator('#editor')
    q.locator('[data-action="tools-group"][data-id="2"]').click()
    q.locator('[data-action="craft-blocks"]').first.click()
    first=ed.locator(':scope > *').first.inner_text()
    q.locator('.kc-block-row').first.get_by_role('button',name='↓').click()
    assert ed.locator(':scope > *').nth(1).inner_text()==first
    q.locator('.kc-block-row').nth(1).get_by_role('button',name='Duplicar').click()
    assert ed.locator(':scope > *').nth(2).inner_text()==first
    q.locator('#kc-block-root').get_by_role('button',name='Cerrar').click()
    q.evaluate("""()=>{const ed=document.querySelector('#editor');const p=document.createElement('p');p.innerHTML='<br>';ed.append(p);ed.focus();const r=document.createRange();r.selectNodeContents(p);r.collapse(true);getSelection().removeAllRanges();getSelection().addRange(r)}""")
    q.keyboard.type('/desplegable')
    q.locator('[data-kc-command="toggle"]').wait_for()
    q.screenshot(path='/mnt/data/Kundari-v0.4.5-vista.png')
    q.keyboard.press('Enter')
    assert ed.locator('details').count()==1
    assert 'data-k' not in ed.locator('details').inner_html()
    q.evaluate("window.__test.commitEditor()")
    assert '<details' in q.evaluate('window.__test.getNote().html')
    original=q.evaluate('window.__test.getNote().id')
    q.locator('[data-action="tools-group"][data-id="7"]').click()
    q.locator('[data-action="craft-child"]').click()
    q.locator('#modal input[name="title"]').fill('Subtema de prueba')
    q.locator('#modal button[type="submit"]').click()
    assert ed.locator('a[data-k-note]').count()==1
    child=q.evaluate('window.__test.getState().notes.at(-1).id')
    q.evaluate('window.__test.openNote('+json.dumps(child)+')')
    assert ed.locator('a[data-k-note]').count()==1
    q.locator('[data-action="tools-group"][data-id="7"]').click()
    q.locator('[data-action="craft-backlinks"]').first.click()
    q.locator('#modal [data-action="craft-open-linked"]').click()
    assert q.evaluate('window.__test.getNote().id')==original
    assert ed.locator('details').count()==1
    q.evaluate("window.__test.go('notes')")
    q.locator('[data-action="notes-more"]').click();q.locator('[data-action="craft-daily"]').click()
    daily=q.evaluate('window.__test.getNote().id')
    q.evaluate("window.__test.go('notes')")
    q.locator('[data-action="notes-more"]').click();q.locator('[data-action="craft-daily"]').click()
    assert q.evaluate('window.__test.getNote().id')==daily
    assert not errors,errors
    print('PASS: ordenar, duplicar, comando /, desplegable persistente, subpágina, enlaces entrantes y nota diaria única.')
    b.close()
