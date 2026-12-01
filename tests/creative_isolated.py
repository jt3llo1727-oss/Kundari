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
    def end_cursor():
        q.evaluate("""()=>{const e=document.querySelector('#editor');e.focus();const r=document.createRange();r.selectNodeContents(e);r.collapse(false);getSelection().removeAllRanges();getSelection().addRange(r)}""");q.wait_for_timeout(100)
    q.locator('[data-action="tools-group"][data-id="2"]').click()
    for key in ['columns3','heading','callout','chain','banner']:
        end_cursor();q.locator('[data-action="insert-block"]').click();assert q.locator('.creative-tile').count()==13
        q.locator('[data-action="add-block"][data-id="'+key+'"]').click()
    assert ed.locator('.note-cols-3 .note-column').count()==3
    assert ed.locator('.note-heading').count()==1
    q.evaluate("""()=>{const e=document.querySelector('#editor'),p=e.querySelector('.note-callout p');e.focus();const r=document.createRange();r.selectNodeContents(p);r.collapse(true);getSelection().removeAllRanges();getSelection().addRange(r)}""");q.wait_for_timeout(100)
    q.locator('[data-action="creative-style"]').click();q.locator('[name="bg"]').fill('#e0ebda');q.locator('[name="radius"]').fill('16');q.locator('#dialog-form button').click();assert '16px' in ed.locator('.note-callout').get_attribute('style')
    end_cursor();q.locator('[data-action="creative-stickers"]').click();q.locator('[data-action="creative-sticker-add"][data-id="1"]').click();assert ed.locator('img.note-sticker').count()==1
    q.locator('[data-action="creative-paper"]').click();q.locator('[name="paper"]').select_option('dots');q.locator('[name="accent"]').fill('#365b83');q.locator('[name="remember"]').check();q.locator('#dialog-form button').click()
    assert q.locator('.editor-wrap').get_attribute('data-paper')=='dots'
    q.locator('#creative-zoom').select_option('80');assert q.evaluate('window.__test.getNote().appearance.zoom')==80
    q.locator('[data-action="tools-group"][data-id="3"]').click();q.locator('[data-action="creative-save-template"]').click();q.locator('[name="name"]').fill('Mi plantilla visual');q.locator('#dialog-form button').click()
    assert q.evaluate('window.__test.getState().profile.creativeTemplates.length')==1
    q.locator('#note-mode').select_option('paged');assert ed.locator('.note-cols-3 .note-column').count()==3
    assert ed.locator('img.note-sticker').count()==1
    q.locator('[data-action="tools-side"]').click();q.locator('[data-action="tools-group"][data-id="2"]').click();q.screenshot(path='/tmp/kundari-034-creative.png')
    q.evaluate('window.__test.go("design")');q.locator('[data-action="creative-template-new"]').click();assert ed.locator('.note-cols-3 .note-column').count()==3
    assert q.locator('.editor-wrap').get_attribute('data-paper')=='dots'
    assert not errors,errors
    print('PASS: 13 bloques, tres columnas, estilo, sticker PNG, papel, zoom, paleta, plantilla guardada, cambio de modo y reapertura.')
    b.close()
