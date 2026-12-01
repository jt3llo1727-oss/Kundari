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
    code+='\nmodules.storage={load:async()=>null,save:async v=>{window.__snapshot=structuredClone(v)},putBlob:async(id,b)=>window.__blobs.set(id,b),getBlob:async(id)=>window.__blobs.get(id),delBlob:async(id)=>window.__blobs.delete(id),replaceAll:async()=>{}};'
    app=(root/'app.js').read_text();app=re.sub(r"import\s*\{([^}]+)\}\s*from\s*'\./([^']+)\.js';",lambda m:'const {'+m[1]+'}=modules['+json.dumps(m[2])+'];',app)
    # about:blank has no service worker access; do not invoke registration in this harness.
    app=app.replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,measurePages,buildDocx,pageLayout,getNote:note,commitEditor,render};'
    q.evaluate('window.__blobs=new Map()');q.evaluate('(async()=>{'+code+'})()')
    q.on('dialog',lambda d:d.accept())
    q.locator('[data-action="onboard-finish"]').click()
    q.evaluate('window.__test.go("billing")')
    assert q.locator('.billing-card').count()==8
    q.locator('[data-action="billing-select"][data-id="trial"]').click()
    q.locator('[data-action="billing-confirm"]').click()
    q.locator('.billing-history').wait_for()
    assert 'Prueba gratuita' in q.locator('.billing-history').inner_text()
    q.locator('[data-action="billing-cancel"]').click()
    assert q.locator('[data-action="billing-select"][data-id="trial"]').is_disabled()
    q.locator('[data-action="billing-select"][data-id="month"]').click()
    q.locator('#billing-method').select_option('spei')
    q.locator('[data-action="billing-confirm"]').click()
    q.wait_for_function('window.__snapshot.billing.history.length===2')
    assert q.evaluate('window.__snapshot.billing.history[1].method')=='spei'
    assert '$0 cobrado' in q.locator('.billing-history').inner_text()
    q.locator('[data-action="billing-cancel"]').click()
    q.locator('[data-action="billing-select"][data-id="month"]').wait_for()
    q.screenshot(path='/mnt/data/Kundari-v0.4.1-planes.png',full_page=True)
    q.evaluate('window.__test.go("settings")')
    q.locator('[data-action="go"][data-id="billing"]').last.click()
    assert q.locator('.billing-card').count()==8
    q.set_viewport_size({'width':390,'height':844})
    assert q.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
    assert not errors,errors
    print('PASS: catalog, trial, cancel, select method, local snapshot, settings, mobile layout')
    b.close()
