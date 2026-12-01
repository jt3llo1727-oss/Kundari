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
    q.locator('.nav [data-id="pet"]').click()
    q.locator('[data-action="choose-pet"][data-id="Dinosaurio"]').click()
    assert q.locator('#kiremi-companion .dino-rig').count()==1
    q.locator('select[data-profile="personality"]').select_option('Motivador')
    assert q.locator('[data-petpref=visible]').get_attribute('role')=='switch'
    assert q.locator('.k211-identity').count()==2
    q.locator('#pet-name').fill('Dino');q.locator('#pet-name').press('Tab');assert q.evaluate('window.__snapshot.profile.petName')=='Dino'
    q.locator('[data-petpref=petSound]').check();assert q.evaluate('window.__snapshot.profile.petSound')==True
    assert q.locator('#pet21-frequency').input_value()=='30'
    q.locator('#pet21-accessory').select_option('Bufanda');q.locator('#pet21-color').select_option('Lavanda');q.locator('#pet21-room').select_option('Botánico')
    assert q.locator('.k21-room').get_attribute('data-room')=='Botánico'
    assert q.locator('.k21-room-pet').get_attribute('data-color')=='Lavanda'
    assert q.locator('.k21-room-accessory').inner_text()=='🧣'
    q.locator('#pet21-place').select_option('Habitación');assert not q.locator('#kiremi-companion').is_visible()
    q.locator('[data-action="pet-note-preview"]').click();assert q.locator('#k21-preview-note').inner_text()!='Cada pequeño paso cuenta. ♡'
    q.locator('#pet21-place').select_option('Libre');q.locator('#pet21-color').select_option('Salvia');q.locator('#pet21-room').select_option('Academia')
    q.locator('.nav [data-id="home"]').click();q.wait_for_timeout(650);assert q.locator('#kiremi-companion').is_visible()
    d=q.locator('[data-dino="leg0"]').get_attribute('transform');q.wait_for_timeout(450);assert d!=q.locator('[data-dino="leg0"]').get_attribute('transform')
    q.locator('.nav [data-id="pet"]').click();q.locator('#pet21-place').select_option('Habitación');q.locator('#pet21-frequency').select_option('random')
    q.locator('#pet-settings').evaluate('e=>e.scrollIntoView()');q.wait_for_timeout(100);assert q.evaluate('window.__snapshot.profile.petFrequency')=='random'
    q.evaluate('window.scrollTo(0,0)')
    import mimetypes
    for im in q.locator('img[src^="assets/"]').element_handles():
        f=root/im.get_attribute('src')
        if f.is_file():im.evaluate('(e,u)=>e.src=u','data:'+(mimetypes.guess_type(f)[0] or 'image/png')+';base64,'+base64.b64encode(f.read_bytes()).decode())
    q.locator('#toast').evaluate("el=>el.classList.remove('show')")
    q.screenshot(path='/mnt/data/Kundari-v0.21.1-vista.png',full_page=False)
    q.locator('#pet-settings').evaluate('e=>e.scrollIntoView()');q.screenshot(path='/mnt/data/Kundari-v0.21.1-ajustes.png',full_page=False)
    for name in ['home','notes','library','audio','study','agenda','focus','design','market','kairumi','settings','billing']:
        q.locator('.nav [data-id='+name+']').click();assert q.locator('.main').is_visible(),name
    q.locator('.nav [data-id=pet]').click()
    q.set_viewport_size({'width':390,'height':844});q.wait_for_timeout(150);assert q.locator('.k21-hero').bounding_box()['width']<=390
    assert q.evaluate('document.documentElement.scrollWidth')<=392
    q.locator('#pet21-place').select_option('Oculta');assert not q.locator('#kiremi-companion').is_visible()
    assert not errors,errors
    print('PASS: dinosaur gait, accessories, color, room, notes, hidden mode, mobile, save snapshot')
    b.close()
