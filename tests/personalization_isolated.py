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
    q.locator('[data-action="onboard-finish"]').click();q.evaluate('window.__loadFixture()');q.evaluate('window.__test.go("design")')
    q.on('dialog',lambda d:d.accept())
    assert q.locator('.pc-pack').count()==6
    q.locator('[data-action="theme"][data-id="ocean"]').click();assert q.evaluate('document.body.dataset.theme')=='ocean'
    q.locator('[data-action="personal-theme"]').first.click();q.locator('[name="accent"]').fill('#ffffff');q.locator('#dialog-form button[type="submit"]').click();assert q.locator('#modal').is_visible()
    q.locator('[name="accent"]').fill('#365b83');q.locator('#dialog-form button[type="submit"]').click();q.wait_for_function('document.body.dataset.theme==="custom"');assert q.evaluate('getComputedStyle(document.body).getPropertyValue("--accent").trim()')=='#365b83'
    q.locator('[data-action="theme"][data-id="burgundy"]').click()
    q.locator('[data-action="personal-favorite-pack"][data-id="atlas"]').click();assert q.evaluate('window.__test.getState().profile.favoriteCollections.includes("atlas")')
    # Resolve local images for the isolated about:blank test screenshot.
    import mimetypes
    for im in q.locator('img[src^="assets/"]').element_handles():
        f=root/im.get_attribute('src')
        if f.is_file():im.evaluate('(e,u)=>e.src=u','data:'+(mimetypes.guess_type(f)[0] or 'image/png')+';base64,'+base64.b64encode(f.read_bytes()).decode())
    q.locator('.pc-collections').scroll_into_view_if_needed();q.wait_for_timeout(3500)
    q.screenshot(path='/mnt/data/Kundari-v0.7-vista.png',full_page=False)
    q.locator('[data-action="personal-preview-pack"][data-id="atlas"]').click();q.locator('#modal [data-action="personal-apply-pack"]').click()
    q.locator('#editor').wait_for();assert q.evaluate('window.__test.getNote().appearance.accent')=='#365b83';assert q.evaluate('window.__test.getNote().personalCover.symbol')=='medical'
    html=q.evaluate('window.__test.getNote().html')
    q.locator('[data-action="tools-group"][data-id="3"]').click();q.locator('[data-action="personal-packs"]').click();q.locator('#modal [data-action="personal-apply-pack"][data-id="rose"]').click();assert q.evaluate('window.__test.getNote().appearance.paper')=='dots';assert q.evaluate('window.__test.getNote().html')==html
    q.locator('[data-action="personal-note-cover"]').click();q.locator('[name="pattern"]').select_option('diagonal');q.locator('[name="symbol"]').select_option('moon');q.locator('#dialog-form button[type="submit"]').click();q.wait_for_function('window.__test.getNote().personalCover.pattern==="diagonal"')
    q.locator('[data-action="tools-group"][data-id="2"]').click();q.locator('[data-action="creative-stickers"]').click();assert q.locator('#modal .creative-tile').count()==22
    q.locator('[data-action="personal-sticker-add"][data-id="ecg"]').click();assert q.locator('#editor img.note-sticker').count()>=1
    q.evaluate('window.__test.go("notes")');q.locator('.k16-book-edit').first.click();q.locator('[name="pattern"]').select_option('grid');q.locator('#dialog-form button[type="submit"]').click();q.wait_for_function('window.__test.getState().folders[0].bookCover.pattern==="grid"')
    assert q.locator('.k16-shelf .k16-grid').count()>=1
    q.evaluate('window.__test.go("design")');q.set_viewport_size({'width':390,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
    assert not errors,errors
    print('PASS: temas, contraste, favoritos, colecciones, contenido intacto, portadas, stickers y vista móvil.')
    b.close()
