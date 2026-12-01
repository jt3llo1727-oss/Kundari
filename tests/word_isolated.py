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
    ed=q.locator('#editor'); original=ed.inner_html(); demo_html=original
    q.on('dialog', lambda d:d.accept())
    ed.fill('Corazón corazón. Pulmón.')
    q.locator('[data-action="tools-group"][data-id="8"]').click()
    q.locator('[data-action="word-find"]').click()
    q.locator('#word-query').fill('corazón');q.locator('#word-replacement').fill('Músculo')
    assert q.locator('#word-find-result').inner_text()=='2 coincidencias'
    q.locator('[data-action="word-replace-all"]').click()
    assert ed.inner_text()=='Músculo Músculo. Pulmón.'
    q.locator('[data-action="word-history"]').click();q.locator('[data-action="word-restore"]').first.click()
    assert ed.inner_text()=='Corazón corazón. Pulmón.'
    q.locator('#editor').evaluate("el=>{el.innerHTML='<p>Hola <b>mundo</b></p>';el.focus();const r=document.createRange();r.selectNodeContents(el.firstChild);getSelection().removeAllRanges();getSelection().addRange(r)}")
    q.wait_for_timeout(150)
    q.locator('[data-action="word-case"]').click();q.locator('[data-action="word-case-apply"][data-id="upper"]').click()
    assert 'HOLA <b>MUNDO</b>' in ed.inner_html(), ed.inner_html()
    q.locator('[data-action="word-stats"]').click();assert 'Palabras: 2' in q.locator('#modal').inner_text();q.locator('[data-action="close"]').click()
    q.locator('[data-action="tools-group"][data-id="7"]').click();q.locator('[data-action="word-symbols"]').click();q.locator('[data-action="word-symbol-add"][data-id="Δ"]').click();assert 'Δ' in ed.inner_text()
    q.locator('[data-action="word-reference"]').click();q.locator('[name="author"]').fill('Autor de prueba');q.locator('[name="title"]').fill('Libro');q.locator('#dialog-form button[type="submit"]').click();assert 'Autor de prueba' in ed.inner_text()
    original=ed.inner_html()
    q.locator('[data-action="toggle-sidebar"]').click()
    for width in [1440,1024,390]:
        q.set_viewport_size({'width':width,'height':900})
        for mode in ['top','side']:
            q.locator('[data-action="tools-'+mode+'"]').click()
            for i in range(10):
                q.locator('[data-action="tools-group"][data-id="'+str(i)+'"]').click()
                assert q.locator('.ribbon button:visible').count()>0,(width,mode,i)
                assert ed.inner_html()==original
    q.set_viewport_size({'width':1440,'height':1000});q.locator('[data-action="tools-top"]').click();q.locator('[data-action="tools-group"][data-id="8"]').click()
    q.locator('#editor').evaluate('(e,h)=>{e.innerHTML=h;e.dispatchEvent(new Event(\'input\',{bubbles:true}))}',demo_html)
    q.wait_for_timeout(3500)
    q.screenshot(path='/mnt/data/Kundari-v0.4.3-vista.png')
    assert not errors,errors
    print('PASS: búsqueda, reemplazo, historial, mayúsculas con formato, estadísticas, símbolos, referencias y diez pestañas en tres anchos.')
    b.close()
