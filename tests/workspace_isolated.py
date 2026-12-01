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
    original=ed.inner_html()
    q.set_viewport_size({'width':1280,'height':900})
    toggle=q.locator('[data-action="toggle-sidebar"]')
    initial_width=q.locator('.main').bounding_box()['width']
    assert q.locator('.sidebar').is_visible()
    q.evaluate("""()=>{const e=document.querySelector('#editor');e.focus();const r=document.createRange();r.selectNodeContents(e.querySelector('h1'));getSelection().removeAllRanges();getSelection().addRange(r)}""")
    q.wait_for_timeout(100)
    toggle.click();assert not q.locator('.sidebar').is_visible();assert toggle.get_attribute('aria-expanded')=='false'
    assert q.locator('.main').bounding_box()['width']>initial_width+100
    assert ed.inner_html()==original
    q.locator('[data-action="tools-group"][data-id="0"]').click()
    q.locator('[data-cmd="bold"]').click();assert '<b>' in ed.inner_html() or 'font-weight' in ed.inner_html() or '<strong>' in ed.inner_html()
    q.locator('#note-mode').select_option('paged');q.wait_for_timeout(100)
    q.locator('[data-action="fit-paper"]').click();q.wait_for_timeout(100)
    assert q.locator('[data-action="fit-paper"]').get_attribute('aria-pressed')=='true'
    for width,height in [(1280,900),(1024,768),(390,844)]:
        q.set_viewport_size({'width':width,'height':height});q.wait_for_timeout(150)
        dims=q.evaluate("""()=>{let t=document.querySelector('#paper-track'),w=document.querySelector('.paper-scroll'),r=t.getBoundingClientRect();return {right:r.right,bottom:r.bottom,width:w.clientWidth,wrapRight:w.getBoundingClientRect().right,zoom:parseFloat(t.style.zoom)}}""")
        assert dims['bottom']<=height+2,dims
        assert dims['zoom']>0,dims
    q.set_viewport_size({'width':1280,'height':900});q.wait_for_timeout(100)
    q.locator('[data-action="tools-hide"]').click();q.wait_for_timeout(100)
    q.wait_for_timeout(3600);q.screenshot(path='/tmp/kundari-035-full.png')
    q.locator('#creative-zoom').select_option('80');q.wait_for_timeout(100);assert q.locator('[data-action="fit-paper"]').get_attribute('aria-pressed')=='false'
    q.locator('[data-action="tools-top"]').click()
    toggle.click();assert q.locator('.sidebar').is_visible()
    toggle.click();q.evaluate('window.__test.go("home")');assert not q.locator('.sidebar').is_visible()
    q.locator('[data-action="toggle-sidebar"]').click();assert q.locator('.sidebar').is_visible()
    q.locator('[data-action="open-note"]').first.click();assert 'Mi primera' in ed.inner_text()
    assert not errors,errors
    print('PASS: menú plegable, ancho recuperado, selección, hoja completa responsive, zoom manual y navegación.')
    b.close()
