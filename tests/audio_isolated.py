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
    q.locator('[data-action="onboard-finish"]').click();q.evaluate('window.__loadFixture()');q.evaluate('window.__test.go("audio")')
    import wave, math, struct
    wav=io.BytesIO()
    with wave.open(wav,'wb') as f:
        f.setnchannels(1);f.setsampwidth(2);f.setframerate(8000);f.writeframes(b''.join(struct.pack('<h',int(18000*(.4+.6*math.sin(i/10000)**2)*math.sin(i*2*math.pi*220/8000))) for i in range(80000)))
    with q.expect_file_chooser() as fc:q.locator('[data-action="import-audio"]').click()
    fc.value.set_files({'name':'Clase de cardiología.wav','mimeType':'audio/wav','buffer':wav.getvalue()})
    q.locator('[data-action="open-audio"]').click()
    q.wait_for_function('document.querySelector("#au-media")?.readyState>=1')
    q.locator('#au-title').fill('Clase de fisiología');q.locator('#au-category').fill('Cardiología')
    q.locator('#au-rate').select_option('1.5');assert q.evaluate('document.querySelector("#au-media").playbackRate')==1.5
    q.locator('#au-media').evaluate('e=>e.currentTime=2');q.locator('#au-marker-label').fill('Concepto importante');q.locator('[data-au="marker"]').click();assert 'Concepto importante'==q.locator('[data-marker]').input_value()
    q.locator('[data-au="a"]').click();q.locator('#au-media').evaluate('e=>e.currentTime=5');q.locator('[data-au="b"]').click();q.locator('[data-au="loop"]').click();assert q.locator('#au-loop').get_attribute('aria-pressed')=='true'
    with q.expect_download() as clip:q.locator('[data-au="clip"]').click()
    with wave.open(str(clip.value.path()),'rb') as out:assert abs(out.getnframes()/out.getframerate()-3)<.05
    q.locator('#au-text').fill('Anotaciones de clase')
    with q.expect_file_chooser() as fc:q.locator('[data-au="import"]').click()
    fc.value.set_files({'name':'clase.srt','mimeType':'text/plain','buffer':b'1\n00:00:02,000 --> 00:00:05,000\nCiclo cardiaco\n\n2\n00:00:05,000 --> 00:00:09,000\nFases del ciclo\n'})
    q.locator('.au-cue').nth(1).wait_for();q.locator('.au-cue textarea').first.fill('Ciclo cardíaco');q.locator('[data-seg="speaker"]').first.fill('Docente')
    q.locator('#au-note').select_option(index=1);q.locator('[data-au="link"]').click()
    with q.expect_download() as dl:q.locator('[data-au="srt"]').click()
    assert 'Docente: Ciclo cardíaco' in Path(dl.value.path()).read_text()
    q.wait_for_timeout(500)
    q.locator('[data-au="close"]').click();q.locator('#audio-query').fill('Concepto importante');assert q.locator('.au-library-item').count()==1
    q.locator('[data-action="open-audio"]').click();assert q.locator('#au-title').input_value()=='Clase de fisiología';assert q.locator('.au-cue textarea').first.input_value()=='Ciclo cardíaco'
    q.locator('[data-au="create-note"]').click();q.wait_for_function('document.querySelector("#editor")?.innerText.includes("Ciclo cardíaco")');assert q.locator('[data-action="open-audio"]').count()>=1
    assert not errors,errors
    print('PASS: WAV real, marcadores, reproducción, velocidad, bucle A-B, subtítulos, exportación SRT, persistencia simulada, búsqueda y nota vinculada.')
    b.close()
