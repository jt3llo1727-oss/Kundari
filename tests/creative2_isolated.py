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
    q.locator('.editor-tabs [data-action="free-canvas"]').click()
    q.locator('[data-kd="sample"]').click()
    q.locator('[data-kd="add"][data-kind="rect"]').click()
    q.locator('[data-prop="gradient"]').check()
    q.locator('[data-prop="fill2"]').fill('#336699')
    q.locator('[data-prop="fill2"]').dispatch_event('change')
    assert q.evaluate('window.__test.getNote().design.objects.at(-1).gradient')
    q.locator('.kd-layers button').nth(1).click(modifiers=['Shift'])
    q.locator('[data-kd="group"]').click()
    old=q.evaluate('window.__test.getNote().design.objects.filter(x=>x.group).map(x=>({id:x.id,x:x.x}))')
    assert len(old)==2
    q.locator('.kd-board').focus();q.keyboard.press('ArrowRight')
    new=q.evaluate('window.__test.getNote().design.objects.filter(x=>x.group).map(x=>({id:x.id,x:x.x}))')
    assert all(b['x']==a['x']+1 for a,b in zip(old,new))
    q.locator('[data-kd="ungroup"]').click()
    assert q.evaluate('window.__test.getNote().design.objects.every(x=>!x.group)')
    q.locator('[data-kd="page-add"]').click()
    q.locator('[data-kd="slide-sample"]').click()
    q.locator('[data-kd="page-copy"]').click()
    assert q.locator('.kd-page-list button').count()==3
    q.locator('[data-kd="page-prev"]').click()
    q.locator('[data-kd="page-add"]').click()
    q.locator('[data-kd="board-sample"]').click()
    assert q.evaluate('window.__test.getNote().design.pages.at(-1).objects.length')==19
    q.locator('[data-kd="present"]').click()
    assert q.locator('.kd-presentation').is_visible()
    q.locator('[data-kd="present-prev"]').click()
    assert '3 / 4' in q.locator('.kd-present-title').inner_text()
    q.locator('[data-kd="present-exit"]').click()
    q.locator('[data-page="0"]').click()
    assert q.locator('.kd-layers button').count()==12
    q.locator('[data-page="1"]').click()
    q.locator('[data-kd="close"]').click()
    q.locator('.editor-tabs [data-action="free-canvas"]').click()
    assert q.locator('.kd-page-list button').count()==4
    q.locator('[data-page="3"]').click()
    q.screenshot(path='/mnt/data/Kundari-v0.14-vista.png')
    with q.expect_download() as download:
        q.locator('[data-kd="png"]').click()
    assert download.value.suggested_filename.endswith('.png')
    q.locator('[data-kd="insert"]').click();q.wait_for_timeout(500)
    assert q.locator('#editor img[src^="data:image/png"]').count()>0
    assert not errors,errors
    print('PASS: degradado, grupo, movimiento conjunto, desagrupar, páginas, duplicar, reordenar, plantillas, presentación, reapertura, PNG e inserción.')
    b.close()
