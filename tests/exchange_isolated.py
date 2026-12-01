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
    from docx import Document
    from pptx import Presentation
    from pptx.util import Inches
    doc=Document();doc.add_heading('Fisiología',level=1);p=doc.add_paragraph();p.add_run('Corazón').bold=True;table=doc.add_table(rows=1,cols=2);table.cell(0,0).text='A';table.cell(0,1).text='B';out=io.BytesIO();doc.save(out)
    q.locator('[data-action="tools-group"][data-id="5"]').click()
    with q.expect_file_chooser() as fc:q.locator('[data-action="exchange-import"]').click()
    fc.value.set_files({'name':'Cardio.docx','mimeType':'application/vnd.openxmlformats-officedocument.wordprocessingml.document','buffer':out.getvalue()})
    q.wait_for_function("document.querySelector('#editor')?.innerText.includes('Corazón')")
    ed=q.locator('#editor');assert ed.locator('h1').inner_text()=='Fisiología';assert ed.locator('strong').inner_text()=='Corazón';assert ed.locator('table td').count()==2
    q.locator('[data-action="tools-group"][data-id="6"]').click();q.locator('[data-action="exchange-header"]').click();q.locator('[name="header"]').fill('Kundari · Cardiología');q.locator('[name="footer"]').fill('Material de estudio');q.locator('#dialog-form button[type="submit"]').click()
    q.locator('[data-action="tools-group"][data-id="9"]').click();q.locator('.word-view [data-action="exchange-preview"]').click();q.wait_for_function("!document.querySelector('#kp-print').disabled")
    assert q.locator('.kp-sheet').count()==1;assert 'Kundari · Cardiología' in q.locator('.kp-header').inner_text();assert '1' in q.locator('.kp-footer').inner_text()
    q.screenshot(path='/mnt/data/Kundari-v0.4.7-vista.png');q.locator('[data-action="close"]').click()
    q.locator('[data-action="tools-group"][data-id="5"]').click();q.locator('[data-action="word-shortcut-export-note"]').click()
    with q.expect_download() as down:q.locator('[data-action="export-docx"]').click()
    with zipfile.ZipFile(down.value.path()) as z:
        assert 'Kundari · Cardiología' in z.read('word/header1.xml').decode()
        assert 'PAGE' in z.read('word/footer1.xml').decode()
        assert 'headerReference' in z.read('word/document.xml').decode()
        for path in z.namelist():
            if path.endswith(('.xml','.rels')):ET.fromstring(z.read(path))
    q.locator('[data-action="close"]').click()
    q.locator('[data-action="tools-group"][data-id="9"]').click()
    # Explicit page break creates a second vertical sheet without modifying the note.
    ed.evaluate("e=>{e.innerHTML+='<div class=note-page-break></div><p>Segunda hoja</p>';e.dispatchEvent(new Event('input',{bubbles:true}))}")
    q.locator('.word-view [data-action="exchange-preview"]').click();q.wait_for_function("!document.querySelector('#kp-print').disabled");assert q.locator('.kp-sheet').count()==2;q.locator('[data-action="close"]').click()
    q.locator('[data-action="tools-group"][data-id="5"]').click()
    prs=Presentation();sl=prs.slides.add_slide(prs.slide_layouts[6]);sl.shapes.add_textbox(Inches(1),Inches(1),Inches(3),Inches(1)).text='Diapositiva de prueba';out=io.BytesIO();prs.save(out)
    with q.expect_file_chooser() as fc:q.locator('[data-action="exchange-import"]').click()
    fc.value.set_files({'name':'Clase.pptx','mimeType':'application/vnd.openxmlformats-officedocument.presentationml.presentation','buffer':out.getvalue()});q.wait_for_function("document.querySelector('#editor')?.innerText.includes('Diapositiva de prueba')")
    q.locator('[data-action="tools-group"][data-id="5"]').click()
    with q.expect_file_chooser() as fc:q.locator('[data-action="exchange-import"]').click()
    fc.value.set_files({'name':'Apuntes.md','mimeType':'text/markdown','buffer':b'# Tema\n**Importante**\n- concepto'});q.wait_for_function("document.querySelector('#editor')?.innerText.includes('Importante')")
    q.locator('[data-action="word-shortcut-export-note"]').click()
    with q.expect_download() as down:q.locator('[data-action="exchange-md"]').click()
    assert '**Importante**' in Path(down.value.path()).read_text()
    assert q.locator('#editor strong').inner_text()=='Importante';assert not errors,errors
    print('PASS: DOCX comprimido, estilos, tablas, PPTX, Markdown, vista vertical, encabezado, pie y numeración')
    b.close()
