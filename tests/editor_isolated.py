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
    # Font catalog and actual selection formatting, not just labels.
    q.evaluate("""()=>{const e=document.querySelector('#editor');e.innerHTML='<p>Texto tipográfico de prueba</p>';e.focus();const r=document.createRange();r.selectNodeContents(e.firstElementChild);getSelection().removeAllRanges();getSelection().addRange(r);}""")
    q.wait_for_timeout(100)
    q.locator('#font-format').select_option('f8');assert 'Trebuchet MS' in ed.inner_html()
    q.evaluate("""()=>{const e=document.querySelector('#editor');e.focus();const r=document.createRange();r.selectNodeContents(e.firstElementChild);getSelection().removeAllRanges();getSelection().addRange(r);}""");q.wait_for_timeout(100)
    q.locator('[data-action="font-library"]').click();assert q.locator('.font-card').count()==18
    q.locator('#font-search').fill('noxu');assert q.locator('.font-card').count()==1
    q.locator('#font-sample-text').fill('Aprender');assert q.locator('.font-sample').inner_text()=='Aprender'
    q.locator('[data-action="font-favorite"]').click();q.locator('#font-only-fav').check();assert q.locator('.font-card').count()==1
    q.locator('[data-action="font-apply"]').click();assert 'Baskerville' in ed.inner_html()
    q.locator('#note-mode').select_option('paged');assert 'Baskerville' in ed.inner_html();q.locator('#note-mode').select_option('continuous')
    assert q.evaluate("window.__test.getState().fontFavorites.includes('f10')")
    print('PASS: catálogo, búsqueda, muestra, favoritas y aplicación persistida de fuente.')
    # Optional real font loading: use a locally installed test font, never bundled.
    import os
    test_font=os.getenv('KUNDARI_TEST_FONT')
    if test_font:
        q.locator('[data-action="font-library"]').click();q.once('dialog',lambda d:d.accept())
        with q.expect_file_chooser() as fc:q.locator('[data-action="font-import"]').click()
        fc.value.set_files(test_font)
        q.wait_for_function("window.__test.getState().importedFonts.length===1")
        q.wait_for_function("document.querySelector('.font-card')?.innerText.includes('Archivo local')")
        assert q.evaluate("[...document.fonts].some(f=>f.family.startsWith('KundariLocal-')&&f.status==='loaded')")
        q.locator('[data-action="close"]').click();print('PASS: importación real de fuente local TTF.')

    # Content longer than a page, measured in actual CSS layout.
    q.evaluate("""()=>{let e=document.querySelector('#editor');e.innerHTML='<h1>Prueba</h1>'+Array.from({length:55},(_,i)=>'<p>'+i+' — '+('Apuntes y conocimiento. '.repeat(12))+'</p>').join('');e.dispatchEvent(new Event('input',{bubbles:true}));}""")
    q.locator('#note-mode').select_option('paged');q.wait_for_timeout(250)
    pages=q.locator('#page-count').inner_text();print('PAGINAS',pages);assert int(pages.split()[0])>1
    assert q.evaluate("document.querySelector('#editor').scrollWidth > document.querySelector('#editor').clientWidth")
    q.locator('#note-mode').select_option('continuous');assert '54 —' in ed.inner_text()
    # Verify real selection and insert command via UI; wait for selectionchange.
    q.evaluate("""()=>{const e=document.querySelector('#editor');e.innerHTML='<p>Texto <b>en negrita</b></p><table><tbody><tr><td>Uno</td><td>Dos</td></tr><tr><td>Tres</td><td>Cuatro</td></tr></tbody></table><p>Final</p>';e.focus();const r=document.createRange();r.selectNodeContents(e.querySelector('td'));r.collapse(true);const s=getSelection();s.removeAllRanges();s.addRange(r);e.dispatchEvent(new Event('input',{bubbles:true}));}""");q.wait_for_timeout(100)
    q.locator('[data-action="tools-group"][data-id="2"]').click();q.locator('[data-action="table-tools"]').click();q.locator('[data-id="add-row"]').click();assert ed.locator('tr').count()==3
    q.evaluate("""()=>{const e=document.querySelector('#editor');const r=document.createRange();r.selectNodeContents(e.lastElementChild);r.collapse(false);e.focus();getSelection().removeAllRanges();getSelection().addRange(r);}""");q.wait_for_timeout(100)
    q.locator('[data-action="insert-block"]').click();q.locator('[data-id="columns"]').click();assert ed.locator('.note-columns').count()==1
    q.locator('[data-action="page-config"]').click();q.locator('[name="paper"]').select_option('Carta');q.locator('[name="orientation"]').select_option('landscape');q.locator('#dialog-form button').click();assert 'Carta' in q.locator('.paper-info').inner_text();assert ed.locator('.note-columns').count()==1
    q.locator('#note-mode').select_option('continuous');assert ed.locator('.note-columns').count()==1
    # Validate DOCX package emitted by actual exporter.
    out=q.evaluate("""async()=>{const t=window.__test;const {blob}=t.buildDocx(document.querySelector('#editor'),'Prueba',t.pageLayout(t.getNote().layout));return Array.from(new Uint8Array(await blob.arrayBuffer()));}""")
    z=zipfile.ZipFile(io.BytesIO(bytes(out)));assert z.testzip() is None
    for path in z.namelist():
        if path.endswith(('.xml','.rels')):ET.fromstring(z.read(path))
    assert b'<w:tbl>' in z.read('word/document.xml');assert b'en negrita' in z.read('word/document.xml')
    # Capture current interface as render (isolated, assets not served).
    q.evaluate("""()=>{const e=document.querySelector('#editor');e.innerHTML='<h1>Fisiología cardíaca</h1><p>Documento de ejemplo · Kundari</p><h2>01. Conceptos clave</h2><p>El corazón impulsa la sangre a través de la circulación.</p><div class="note-callout"><strong>Recuerda</strong><p>Frecuencia cardíaca × volumen sistólico → gasto cardíaco.</p></div><div class="note-columns"><div class="note-column"><h3>Sístole</h3><p>Contracción.</p></div><div class="note-column"><h3>Diástole</h3><p>Relajación.</p></div></div><p class="note-formula">GC = FC × VS</p><table><tbody><tr><th>Concepto</th><th>Descripción</th></tr><tr><td>Frecuencia</td><td>Latidos por minuto</td></tr></tbody></table>';e.dispatchEvent(new Event('input',{bubbles:true}));}""")
    # Test switching pets, without refresh, through real component (canvas asset loads unavailable in harness).
    q.locator('[data-action="go"][data-id="settings"]').first.click();q.locator('[data-action="choose-pet"][data-id="Mapache"]').click();assert q.locator('#kiremi-companion img').first.get_attribute('src').endswith('mapache.png');q.locator('[data-action="choose-pet"][data-id="Hurón"]').click();assert q.locator('#kiremi-companion img').first.get_attribute('src').endswith('huron.png')
    assert not errors,errors
    print('PASS: DOM aislado: paginación, retorno continuo, filas, bloques, configuración y conservación de contenido, DOCX válido como ZIP/XML, cambio inmediato de mascota; sin excepciones JS.')
    b.close()
