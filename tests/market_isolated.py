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
    q.locator('[data-action="onboard-finish"]').click();q.evaluate('window.__loadFixture()');q.evaluate('window.__test.go("market")')
    q.on('dialog',lambda d:d.accept())
    def click(cmd,key=None):
        q.locator(f'[data-mk="{cmd}"]'+(f'[data-key="{key}"]' if key is not None else '')).first.click()
    assert q.locator('.mk-card').count()==4
    q.locator('#mk-query').fill('guia');assert q.locator('.mk-card').count()==1;q.locator('#mk-query').fill('')
    click('favorite','example-guide');click('tab','favorites');assert q.locator('.mk-card').count()==1
    click('tab','profile');q.locator('#mk-profile [name="name"]').fill('Alias de prueba');q.locator('#mk-profile button[type="submit"],#mk-profile button').first.click()
    click('create');q.locator('#mk-create [name="title"]').fill('Guía propia');q.locator('#mk-create [name="description"]').fill('Recurso de prueba');q.locator('#mk-source [name="note"]').first.check();q.locator('#mk-create [name="rights"]').check();q.locator('#mk-create button.primary').click()
    q.wait_for_function('window.__snapshot.marketData.resources.length===1');assert 'Guía propia' in q.locator('.mk-card').inner_text()
    own=q.evaluate('window.__test.getState().marketData.resources[0].id');click('preview',own)
    with q.expect_download() as dl:click('export',own)
    import tempfile
    path=Path(tempfile.mkdtemp())/'resource.kundari.json';dl.value.save_as(str(path));assert json.loads(path.read_text())['format']=='kundari-resource'
    q.locator('#mk-package').set_input_files(str(path));q.locator('.mk-preview').wait_for();assert 'NO VERIFICADO' in q.locator('.mk-preview').inner_text();click('accept-package');assert q.locator('.mk-card').count()==2
    click('tab','explore');click('preview','example-guide');click('acquire','example-guide');assert q.evaluate('window.__test.getState().profile.creativeTemplates.some(t=>t.title==="Guía de estudio esencial")')
    click('preview','example-cards');click('acquire','example-cards');assert q.evaluate('window.__test.getState().cards.length')==3
    click('preview','example-planner');click('acquire','example-planner');q.locator('#editor').wait_for();assert q.evaluate('window.__test.getState().notes.length')==3
    q.evaluate('window.__test.go("market")');click('tab','history');assert '$0 MXN cobrado' in q.locator('#market-center').inner_text()
    # malicious import is inert and does not retain URLs, handlers or styles.
    bad={'format':'kundari-resource','version':1,'resource':{'kind':'note','title':'Prueba HTML','author':'Autor','documents':[{'title':'T','html':'<p onclick="alert(1)">Hola<a href="https://example.com"> enlace</a><img src="https://example.com/x.png"><script>alert(1)</script></p>'}]}}
    q.locator('#mk-package').set_input_files({'name':'test.kundari.json','mimeType':'application/json','buffer':json.dumps(bad).encode()});q.locator('.mk-preview').wait_for();assert q.locator('.mk-preview-content img,.mk-preview-content script,.mk-preview-content [onclick],.mk-preview-content a').count()==0;click('close-preview')
    click('tab','mine');click('remove',q.evaluate('window.__test.getState().marketData.resources[1].id'));click('tab','explore');q.set_viewport_size({'width':1440,'height':1100});q.wait_for_timeout(200)
    for im in q.locator('img[src^="assets/"]').element_handles():
        f=root/im.get_attribute('src')
        if f.is_file():
            import mimetypes
            im.evaluate('(e,u)=>e.src=u','data:'+(mimetypes.guess_type(f)[0] or 'image/png')+';base64,'+base64.b64encode(f.read_bytes()).decode())
    q.wait_for_timeout(3600);q.screenshot(path='/mnt/data/Kundari-v0.9-vista.png')
    q.set_viewport_size({'width':390,'height':844});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+2')
    assert not errors,errors
    print('PASS catálogo, búsqueda, favoritos, perfil, creación, exportación/importación, plantilla, tarjetas, colección, historial, HTML seguro y móvil.')
    b.close()
