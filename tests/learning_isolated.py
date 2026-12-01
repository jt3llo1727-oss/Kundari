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
    q.locator('.nav [data-id="learning"]').click()
    from PIL import Image, ImageDraw
    im=Image.new('RGB',(600,350),'#f8f1e7');dr=ImageDraw.Draw(im);dr.ellipse((130,55,470,295),fill='#b65a62');dr.text((240,160),'Estructura de prueba',fill='white');buf=io.BytesIO();im.save(buf,format='PNG')
    q.locator('#k19-image').set_input_files({'name':'Esquema.png','mimeType':'image/png','buffer':buf.getvalue()});stage=q.locator('#k19-image-stage');stage.wait_for();box=stage.bounding_box();q.mouse.move(box['x']+box['width']*.25,box['y']+box['height']*.3);q.mouse.down();q.mouse.move(box['x']+box['width']*.6,box['y']+box['height']*.5,steps=8);q.mouse.up();assert q.locator('.k19-mask').count()==1
    q.locator('[name="label"]').fill('Respuesta de prueba');q.get_by_role('button',name='Guardar respuesta').click();q.get_by_role('button',name='Repasar pendientes').click();q.get_by_role('button',name='Mostrar respuesta').click();assert q.get_by_text('Respuesta de prueba',exact=True).count()==1;q.get_by_role('button',name='Lo sabía').click();assert q.get_by_text('¡Repaso completo!').count()==1
    q.locator('[data-learn="tab"][data-key="maps"]').click();q.get_by_role('button',name='+ Nuevo mapa').click();q.locator('[data-lform="map-meta"] [name="title"]').fill('Mapa de estudio');q.locator('[data-lform="map-meta"] button').click();q.locator('[data-lform="node"] [name="label"]').fill('Fisiología');q.get_by_role('button',name='Agregar rama').click();assert q.locator('.k19-map-scroll svg g').count()==2
    q.locator('[data-lform="node"] [name="label"]').fill('Diagnóstico');q.get_by_role('button',name='Agregar rama').click();assert q.locator('.k19-map-scroll svg g').count()==3
    with q.expect_download() as dl:q.get_by_role('button',name='Descargar SVG').click()
    assert dl.value.suggested_filename.endswith('.svg')
    q.locator('[data-learn="tab"][data-key="references"]').click();q.locator('[name="title"]').fill('Artículo de ejemplo');q.locator('[name="authors"]').fill('García, A.');q.locator('[name="year"]').fill('2026');q.get_by_role('button',name='Guardar referencia').click();assert q.locator('.k19-ref').count()==1
    q.locator('#k19-style').select_option('vancouver');assert 'Artículo de ejemplo. 2026.' in q.locator('.k19-ref p').inner_text()
    with q.expect_download() as dl:q.get_by_role('button',name='Exportar bibliografía TXT').click()
    assert dl.value.suggested_filename=='Bibliografía.txt'
    q.locator('[data-learn="tab"][data-key="maps"]').click();q.get_by_role('button',name='Mapa de estudio',exact=True).click();assert q.locator('.k19-map-scroll svg g').count()==3
    q.evaluate("()=>{window.__test.getState().profile.pet='Sin mascota'}")
    import mimetypes
    for im in q.locator('img[src^="assets/"]').element_handles():
        f=root/im.get_attribute('src')
        if f.is_file():im.evaluate('(e,u)=>e.src=u','data:'+(mimetypes.guess_type(f)[0] or 'image/png')+';base64,'+base64.b64encode(f.read_bytes()).decode())
    q.locator('#toast').evaluate("el=>el.classList.remove('show')")
    q.screenshot(path='/mnt/data/Kundari-v0.19-vista.png',full_page=True)
    q.get_by_role('button',name='Crear apunte con esquema').click();assert q.locator('#note-title').input_value()=='Mapa de estudio';assert 'Fisiología' in q.locator('#editor').inner_text()
    assert not errors,errors
    print('PASS: image occlusion, review, map, SVG, references, TXT, notes')
    b.close()
