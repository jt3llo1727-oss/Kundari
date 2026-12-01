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
    ed=q.locator('#editor');assert ed.count()==1
    assert q.locator('.ribbon-label').all_text_contents()==['Texto','Párrafo','Historial','Insertar','Documento']
    for sel in ['#block-format','#font-format','#font-size','#text-color','#highlight-color','#line-spacing','[data-action="font-library"]','[data-action="table-tools"]','[data-action="image-tools"]','[data-action="crop-image"]','[data-action="insert-formula"]','[data-action="insert-page-break"]','[data-action="show-toc"]']:
        assert q.locator('.ribbon '+sel).count()==1,sel
    assert q.locator('.ribbon [data-cmd]').count()==17
    q.evaluate("""()=>{const e=document.querySelector('#editor');e.innerHTML='<p>Prueba de barra</p>';e.focus();const r=document.createRange();r.selectNodeContents(e.firstElementChild);getSelection().removeAllRanges();getSelection().addRange(r);} """)
    q.wait_for_timeout(100)
    q.locator('[data-cmd="bold"]').click();assert '<b>' in ed.inner_html() or 'font-weight' in ed.inner_html() or '<strong>' in ed.inner_html()
    q.locator('[data-action="tools-group"][data-id="1"]').click();q.locator('[data-cmd="justifyCenter"]').click();assert 'center' in ed.inner_html()
    original=ed.inner_html()
    for w in [1440,1280,1024,390]:
        q.set_viewport_size({'width':w,'height':950});q.wait_for_timeout(100)
        for mode in ['top','side','hide']:
            q.locator('[data-action="tools-'+mode+'"]').click()
            assert q.locator('.writing-workspace').get_attribute('data-tool-layout')==('hidden' if mode=='hide' else mode)
            assert q.locator('.tool-dock').is_visible()==(mode!='hide')
            assert ed.inner_html()==original
            if mode!='hide':
                q.locator('[data-action="tools-group"][data-id="3"]').click()
                assert q.locator('.ribbon [data-action="show-toc"]').is_visible()
                assert q.locator('.ribbon').evaluate('(e)=>e.scrollWidth<=e.clientWidth+2'),(w,mode)
                assert not q.locator('.ribbon [data-cmd="bold"]').is_visible()
    q.set_viewport_size({'width':1280,'height':900})
    q.locator('[data-action="tools-side"]').click();q.locator('[data-action="tools-group"][data-id="0"]').click()
    q.locator('[data-action="editor-focus"]').click();assert not q.locator('.sidebar').is_visible()
    assert ed.inner_html()==original
    q.locator('[data-action="editor-focus"]').click();assert q.locator('.sidebar').is_visible()
    q.locator('[data-action="tools-top"]').click()
    q.evaluate('()=>window.__test.go("home")');q.locator('[data-action="open-note"]').first.click()
    assert q.locator('.writing-workspace').get_attribute('data-tool-layout')=='top'
    assert ed.inner_text().strip()=="Prueba de barra", (ed.inner_html(),original)
    q.locator('[data-action="tools-side"]').click()
    q.locator('[data-action="tools-group"][data-id="0"]').click()
    q.screenshot(path='/tmp/kundari-033-side.png')
    q.locator('[data-action="tools-top"]').click();q.screenshot(path='/tmp/kundari-033-top.png')
    assert not errors,errors
    print('PASS: grupos, formato, tres ubicaciones, enfoque, contenido conservado y cuatro anchuras en DOM aislado.')
    b.close()
