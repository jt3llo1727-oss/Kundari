"""Isolated browser DOM tests. Uses production JS/CSS, in-memory storage instead of IndexedDB.
Does not verify service-worker caching, native Safari or real storage."""
from pathlib import Path
import re, json, base64, io, zipfile, xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'public'
modules=['first-experience','audio-learning-model','audio-learning','learning-model','learning','market-model','market','academic-model','academic','personalization','study-model','study-center','audio-model','audio-studio','ink-model','ink-studio','craft-tools','free-canvas','word-tools','billing','library-model','library','creative','fonts','reliability','model','editor-tools','docx-export','document-exchange','print-preview','ferret-rig','animal-rigs','ferret-sprites','chameleon-sprites','raccoon-sprites','cerberus-sprites','pet-motion','kairumi-model','kairumi','kairumi-intent','interactive-blocks','kairumi-core','kairumi-personal']
def bundle(name):
    s=(root/(name+'.js')).read_text().replace('import.meta.url','location.href').replace("await import('./document-exchange.js')","modules['document-exchange']")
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
    code+='\nmodules.storage={load:async()=>null,save:async v=>{window.__snapshot=structuredClone(v)},putBlob:async(id,b)=>window.__blobs.set(id,b),getBlob:async(id)=>window.__blobs.get(id),delBlob:async(id)=>window.__blobs.delete(id),replaceAll:async()=>{}};'
    app=(root/'app.js').read_text();app=re.sub(r"import\s*\{([^}]+)\}\s*from\s*'\./([^']+)\.js';",lambda m:'const {'+m[1]+'}=modules['+json.dumps(m[2])+'];',app)
    # about:blank has no service worker access; do not invoke registration in this harness.
    app=app.replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,measurePages,buildDocx,pageLayout,getNote:note,commitEditor,render};'
    q.evaluate('window.__blobs=new Map()');q.evaluate('(async()=>{'+code+'})()')
    q.on('dialog',lambda d:d.accept())
    q.locator('[data-action="onboard-finish"]').click()
    q.evaluate('window.__test.go("library")')
    q.locator('[data-action="lib-folder-new"]').click();q.locator('#lib-folder-name').fill('Medicina');q.locator('[data-action="lib-folder-save"]').click()
    q.locator('.lib-folder [data-action="lib-folder"]').click()
    q.locator('[data-action="lib-folder-new"]').click();q.locator('#lib-folder-name').fill('Cardiología');q.locator('[data-action="lib-folder-save"]').click()
    q.locator('.lib-folder [data-action="lib-folder"]').click()
    with q.expect_file_chooser() as fc:q.locator('[data-action="import-files"]').click()
    from PIL import Image,ImageDraw
    img=Image.new('RGB',(600,800),'#fff5e9');d=ImageDraw.Draw(img);d.text((45,60),'KUNDARI - Atlas de estudio',fill='#5a0f14');d.rectangle((40,120,560,450),outline='#8b6b57',width=4);d.ellipse((150,180,450,410),outline='#5a0f14',width=5);buf=io.BytesIO();img.save(buf,format='PNG')
    fc.value.set_files([{'name':'Atlas cardiaco.png','mimeType':'image/png','buffer':buf.getvalue()},{'name':'Fisiologia.txt','mimeType':'text/plain','buffer':b'El corazon impulsa la sangre.'}])
    q.locator('.lib-book').nth(1).wait_for()
    assert q.locator('.lib-book').count()==2
    q.locator('#lib-search').fill('fisiologia');assert q.locator('.lib-book').count()==1
    q.locator('#lib-search').fill('')
    q.locator('[data-action="lib-view"][data-id="shelf"]').click();assert q.locator('.lib-shelf').count()==1
    q.locator('[data-action="lib-view"][data-id="grid"]').click()
    q.locator('.lib-book').filter(has_text='Atlas cardiaco').locator('[data-action="lib-edit"]').click();q.locator('#lib-title').fill('Atlas cardiovascular');q.locator('#lib-author').fill('Autor de ejemplo');q.locator('#lib-cover-color').select_option('#365B83');q.locator('[data-action="lib-save"]').click()
    q.locator('.lib-book').filter(has_text='Atlas cardiovascular').locator('[data-action="lib-favorite"]').click()
    q.locator('[data-action="lib-only-fav"]').click();assert q.locator('.lib-book').count()==1
    q.locator('[data-action="lib-only-fav"]').click()
    q.screenshot(path='/tmp/kundari-040-library.png')
    q.locator('.lib-book').filter(has_text='Atlas cardiovascular').locator('[data-action="open-file"]').click()
    q.locator('#lib-page-image').wait_for();q.wait_for_function('document.querySelector("#lib-page-image").naturalWidth>0')
    q.locator('[data-action="lib-mode"][data-id="pen"]').click();box=q.locator('#lib-overlay').bounding_box();q.mouse.move(box['x']+50,box['y']+100);q.mouse.down();q.mouse.move(box['x']+130,box['y']+150,steps=8);q.mouse.up();assert q.locator('#lib-overlay polyline').count()==1
    q.locator('[data-action="lib-bookmark"]').click();assert 'Marcada' in q.locator('#lib-mark-btn').inner_text()
    q.locator('[data-action="lib-comments"]').click();q.locator('#lib-comment').fill('Recordar la figura');q.locator('[data-action="lib-comment-save"]').click();assert 'Recordar la figura' in q.locator('#modal').inner_text();q.locator('[data-action="close"]').click()
    q.locator('[data-action="lib-split"]').click();q.locator('[data-action="lib-split-new"]').click();q.locator('#lib-note-edit').fill('Mi apunte vinculado');q.locator('[data-action="lib-link"]').click();q.locator('#lib-page-image').wait_for();q.wait_for_function('document.querySelector("#lib-page-image").naturalWidth>0');assert q.locator('#lib-overlay polyline').count()==1
    q.screenshot(path='/tmp/kundari-040-reader.png')
    q.locator('[data-action="lib-note-full"]').click();assert 'Mi apunte vinculado' in q.locator('#editor').inner_text();q.locator('.lib-note-sources summary').click();q.locator('[data-action="lib-source"]').click();assert 'Mi apunte vinculado' in q.locator('#lib-note-edit').inner_text()
    q.locator('[data-action="lib-back"]').click();q.locator('.lib-book').filter(has_text='Fisiologia').locator('[data-action="open-file"]').click();q.locator('#lib-text').wait_for();assert 'corazon' in q.locator('#lib-text').inner_text();q.locator('[data-action="lib-find"]').click();q.locator('#lib-find-query').fill('corazón');q.locator('[data-action="lib-run-find"]').click();assert 'Coincidencia' in q.locator('#lib-find-results').inner_text();q.locator('[data-action="close"]').click()
    q.locator('[data-action="lib-back"]').click()
    # Generate a minimal standard EPUB with two XHTML chapters in reading order.
    archive=io.BytesIO()
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr('META-INF/container.xml','<container xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OPS/book.opf"/></rootfiles></container>')
        z.writestr('OPS/book.opf','<package xmlns="http://www.idpf.org/2007/opf"><manifest><item id="a" href="a.xhtml"/><item id="b" href="b.xhtml"/></manifest><spine><itemref idref="b"/><itemref idref="a"/></spine></package>')
        z.writestr('OPS/a.xhtml','<html xmlns="http://www.w3.org/1999/xhtml"><head><title>A</title></head><body><h1>Capítulo A</h1><p>Fisiología renal.</p><script>throw Error("no ejecutar")</script></body></html>')
        z.writestr('OPS/b.xhtml','<html xmlns="http://www.w3.org/1999/xhtml"><head><title>B</title></head><body><h1>Capítulo B</h1><p>Corazón y circulación.</p></body></html>')
    with q.expect_file_chooser() as fc:q.locator('[data-action="import-files"]').click()
    fc.value.set_files({'name':'Atlas.epub','mimeType':'application/epub+zip','buffer':archive.getvalue()})
    q.locator('.lib-book').filter(has_text='Atlas.epub').locator('[data-action="open-file"]').click();q.locator('.lib-epub').wait_for();assert 'Capítulo B' in q.locator('#lib-text').inner_text();q.locator('[data-action="lib-next"]').click();assert 'renal' in q.locator('#lib-text').inner_text();assert 'no ejecutar' not in q.locator('#lib-text').inner_text()
    q.locator('[data-action="lib-find"]').click();q.locator('#lib-find-query').fill('corazón');q.locator('[data-action="lib-run-find"]').click();q.locator('[data-action="lib-goto"][data-id="1"]').click();assert 'circulación' in q.locator('#lib-text').inner_text()
    q.locator('[data-action="lib-back"]').click();q.locator('.lib-book').filter(has_text='Atlas cardiovascular').locator('[data-action="open-file"]').click();q.locator('#lib-page-image').wait_for();q.wait_for_function('document.querySelector("#lib-page-image").naturalWidth>0');q.locator('#lib-zoom').select_option('150');assert q.locator('#lib-page-stage').evaluate('(e)=>e.style.width')=='150%';q.locator('#lib-zoom').select_option('100')
    with q.expect_download() as dl:q.locator('[data-action="lib-export-pdf"]').click()
    dl.value.save_as('/tmp/kundari-015-annotated.pdf');assert dl.value.suggested_filename.endswith('-anotado.pdf')
    q.locator('[data-action="lib-mode"][data-id="erase"]').click();box=q.locator('#lib-overlay').bounding_box();q.mouse.click(box['x']+50,box['y']+100);assert q.locator('#lib-overlay polyline').count()==0
    assert not errors,errors
    print('PASS: EPUB spine, text, search, zoom, raster PDF download and eraser.')
    b.close()
