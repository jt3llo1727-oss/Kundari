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
    q.on('dialog', lambda d:d.accept())
    ed.evaluate("e=>{e.innerHTML='<h1>Fisiología</h1><p>Osmolaridad efectiva.</p><h2>Fórmulas</h2><p>Glucosa y sodio.</p>';e.dispatchEvent(new Event('input',{bubbles:true}))}")
    q.locator('[data-action="tools-group"][data-id="7"]').click()
    q.locator('[data-action="pro-index"]').click();assert ed.locator('.note-generated-toc p').count()==3
    q.locator('[data-action="pro-index"]').click();assert ed.locator('.note-generated-toc').count()==1
    ed.evaluate("e=>{e.focus();const r=document.createRange();r.selectNodeContents(e);r.collapse(false);getSelection().removeAllRanges();getSelection().addRange(r)}")
    q.wait_for_timeout(100)
    q.locator('[data-action="pro-equation"]').click();q.locator('[name="kind"]').select_option('fraction');q.locator('[name="a"]').fill('Glucosa');q.locator('[name="b"]').fill('18');q.locator('#dialog-form button[type="submit"]').click();assert ed.locator('.note-fraction').count()==1;assert ed.locator('.note-fraction .note-numerator').inner_text()=='Glucosa';assert ed.locator('.note-fraction > span').count()==2
    q.locator('[data-action="pro-endnote"]').click();q.locator('[name="body"]').fill('Nota de ejemplo');q.locator('#dialog-form button[type="submit"]').click();assert ed.locator('.note-endref').count()==1;assert 'Nota de ejemplo' in ed.locator('.note-endnotes').inner_text()
    q.locator('[data-action="pro-reference"]').click();q.locator('[name="author"]').fill('Autor');q.locator('[name="title"]').fill('Libro');q.locator('[name="year"]').fill('2026');q.locator('#dialog-form button[type="submit"]').click();assert 'Autor' in ed.locator('.note-bibliography').inner_text()
    q.locator('[data-action="tools-group"][data-id="6"]').click();q.locator('[data-action="pro-columns"]').click();q.locator('[name="body"]').fill('Primer párrafo\nSegundo párrafo');q.locator('#dialog-form button[type="submit"]').click();assert ed.locator('.note-flow-2').count()==1;assert ed.locator('.note-flow-2 p').count()==2
    q.locator('[data-action="pro-watermark"]').click();q.locator('[name="watermark"]').fill('BORRADOR');q.locator('#dialog-form button[type="submit"]').click()
    q.locator('[data-action="exchange-header"]').click();q.locator('[name="header"]').fill('Kundari · Medicina');q.locator('#dialog-form button[type="submit"]').click()
    original=ed.inner_html();q.locator('.editor-tabs [data-action="pro-vertical"]').click();q.wait_for_function("!document.querySelector('#pro-save').disabled")
    assert q.locator('.kp-watermark').first.inner_text()=='BORRADOR';assert q.locator('.kp-header').first.inner_text()=='Kundari · Medicina'
    q.locator('[data-action="pro-vertical-save"]').click();assert ed.inner_html()==original
    q.locator('.editor-tabs [data-action="pro-vertical"]').click();q.wait_for_function("!document.querySelector('#pro-save').disabled")
    q.locator('[data-action="pro-vertical-add"]').click();q.locator('.kp-content').last.fill('Nueva página editable');q.locator('[data-action="pro-vertical-save"]').click();assert 'Nueva página editable' in ed.inner_text();assert ed.locator('.note-page-break').count()>=1
    q.locator('.editor-tabs [data-action="pro-vertical"]').click();q.wait_for_function("!document.querySelector('#pro-save').disabled");assert 'Nueva página editable' in q.locator('.kp-content').last.inner_text()
    assert q.locator('.kp-content .note-fraction > span').count()==2;assert q.locator('.kp-content .note-flow-2 p').count()==2;q.screenshot(path='/mnt/data/Kundari-v0.13-vista.png');q.locator('[data-action="close"]').click()
    q.evaluate("window.__test.openNote(window.__test.getNote().id)");assert ed.locator('.note-fraction').count()==1;assert ed.locator('.note-generated-toc').count()==1
    ed.evaluate("e=>{e.insertAdjacentHTML('beforeend','<table><tbody><tr><td>A</td><td>B</td></tr><tr><td>C</td><td>D</td></tr></tbody></table>');e.focus();const r=document.createRange();r.selectNodeContents(e.querySelector('table td'));r.collapse(true);getSelection().removeAllRanges();getSelection().addRange(r);e.dispatchEvent(new Event('input',{bubbles:true}))}")
    q.wait_for_timeout(100);q.locator('[data-action="tools-group"][data-id="2"]').click();q.locator('[data-action="table-tools"]').click();q.locator('[data-action="pro-table-header"]').click();assert ed.locator('table tr').first.locator('th').count()==2
    q.locator('[data-action="table-tools"]').click();q.locator('[data-action="pro-table-width"]').click();assert ed.locator('table').evaluate('e=>e.style.width')=='100%'
    assert not errors,errors
    print('Editor profesional 2.0: PASS')
    b.close()
