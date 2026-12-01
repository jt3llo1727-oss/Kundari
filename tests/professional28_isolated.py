"""First Experience UI with mock storage; actual UI modules."""
from pathlib import Path
import re, json, base64, io, zipfile, xml.etree.ElementTree as ET
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'public'
modules=['kiremi-widget','kairumi-experience','connect-model','connect','first-experience','audio-learning-model','audio-learning','learning-model','learning','market-model','market','academic-model','workspace27','academic','personalization','study-model','study-center','audio-model','audio-studio','ink-model','ink-studio','craft-tools','free-canvas','word-tools','billing','library-model','library','creative','fonts','reliability','model','editor-tools','docx-export','document-exchange','print-preview','ferret-rig','animal-rigs','ferret-sprites','chameleon-sprites','raccoon-sprites','cerberus-sprites','pet-motion','kairumi-model','kairumi','kairumi-intent','interactive-blocks','kairumi-core','kairumi-personal']
def bundle(name):
    s=(root/(name+'.js')).read_text().replace('import.meta.url','location.href')
    if name=='kairumi-personal':s=s.replace('assets/kairumi-sun.svg','data:image/svg+xml;base64,'+base64.b64encode((root/'assets/kairumi-sun.svg').read_bytes()).decode())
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
def setup(q, saved=None):
    q.set_default_timeout(5000)
    q.set_content('<style>'+ (root/'styles.css').read_text()+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>')
    code='const modules={};\n'+'\n'.join('modules['+json.dumps(n)+']=(()=>{'+bundle(n)+'})();' for n in modules)
    code+='\nmodules.storage={load:async()=>structuredClone(window.__snapshot),save:async v=>{window.__snapshot=structuredClone(v)},putBlob:async()=>{},getBlob:async()=>new Blob([new Uint8Array([82,73,70,70,36,0,0,0,87,65,86,69,102,109,116,32,16,0,0,0,1,0,1,0,64,31,0,0,128,62,0,0,2,0,16,0,100,97,116,97,0,0,0,0])],{type:"audio/wav"}),delBlob:async()=>{},replaceAll:async v=>{window.__snapshot=structuredClone(v)}};'
    app=(root/'app.js').read_text();app=re.sub(r"import\s*\{([^}]+)\}\s*from\s*'\./([^']+)\.js';",lambda m:'const {'+m[1]+'}=modules['+json.dumps(m[2])+'];',app)
    app=app.replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
    # Inline the official static assets for screenshots only, since HTTP navigation is blocked here.
    for path,mime in [('assets/books.svg','image/svg+xml'),('assets/logo-referencia.png','image/png'),('assets/icon-192.png','image/png'),('assets/kairumi-sun.svg','image/svg+xml')]:
        app=app.replace(path,'data:'+mime+';base64,'+base64.b64encode((root/path).read_bytes()).decode())
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,commitEditor,action,sanitize,k216InsertBlock,k216Toggle};'
    q.evaluate("""saved=>{window.__snapshot=saved;window.__requests=[];window.fetch=async(url,opts)=>{if(url.endsWith('/status'))return new Response(JSON.stringify({configured:true,model:'modelo-prueba',visionConfigured:true,webConfigured:true}));const body=JSON.parse(opts.body);window.__requests.push(body);return new Response(JSON.stringify({text:'Texto revisado',sources:body.webQuery?[{url:'https://example.org/',title:'Fuente de prueba'}]:undefined,truncated:false,review:{status:'revised',issues:['Se conservó la frase']}}));};window.__local=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>window.__local.get(k)??null,setItem:(k,v)=>window.__local.set(k,v),removeItem:k=>window.__local.delete(k)}})}""",saved)
    q.evaluate('(async()=>{'+code+'})()')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);q=b.new_page(viewport={'width':1440,'height':1000});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.on('dialog',lambda d:d.accept());setup(q)
    q.locator('[data-action="onboard-finish"]').click();q.locator('.k16-book-item').wait_for()
    q.evaluate("""()=>{const s=window.__test.getState();s.folders.push({id:'card',name:'Cardiología',color:'#963c49',bookCover:{color:'#963c49',spine:'#652631',symbol:'line-pulse',pattern:'plain'}});window.__test.go('notes')}""")
    q.locator('.k16-book-edit[data-id=card]').click();q.locator('[data-k28-book-tab="1"]').click();q.locator('[data-k28-pattern=grid]').click();assert q.locator('#k16-cover-preview .k16-grid').count()==1
    q.screenshot(path='/tmp/Kundari-v0.28.1-regression-cuaderno.png');q.locator('[data-k28-book-tab="2"]').click();q.locator('[data-k27-symbol="line-heart"]').click();q.screenshot(path='/tmp/Kundari-v0.28.1-regression-iconos.png');q.locator('#dialog-form button[type=submit]').click();q.locator('#modal').wait_for(state='hidden');assert q.evaluate("window.__test.getState().folders.find(f=>f.id==='card').bookCover.pattern")=='grid';assert q.evaluate("window.__test.getState().folders.find(f=>f.id==='card').bookCover.symbol")=='line-heart'
    q.locator('.k27-book-link[data-id=card]').click();q.evaluate("window.__test.action('new-note')");q.locator('#editor').wait_for();q.evaluate("""()=>{const ed=document.querySelector('#editor');(ed.querySelector('.k215-sheet')||ed).innerHTML='<h2>Apunte de prueba</h2><div class="k16-cols k16-cols-2"><div class="k16-col"><p>Texto izquierdo</p></div><div class="k16-col"><p>Texto derecho</p></div></div><div class="k16-card k16-tone-rose"><h3>Tarjeta original</h3><p><b>Contenido original</b></p></div><p>Final</p>';window.__test.commitEditor()}""")
    q.locator('.k16-col').first.click();q.locator('.k28-track-controls input').first.fill('63');q.locator('.k28-track-controls input').first.dispatch_event('change');assert '63fr' in q.evaluate('window.__test.getState().notes.at(-1).html');q.screenshot(path='/tmp/Kundari-v0.28.1-regression-editor.png')
    # Drag the actual gap and verify durable widths and both texts.
    a=q.locator('.k16-col').first.bounding_box();c=q.locator('.k16-col').nth(1).bounding_box();x=(a['x']+a['width']+c['x'])/2;y=a['y']+a['height']/2;q.mouse.move(x,y);q.mouse.down();q.mouse.move(x-70,y,steps=8);q.mouse.up();html=q.evaluate('window.__test.getState().notes.at(-1).html');assert '63fr' not in html and 'Texto izquierdo' in html and 'Texto derecho' in html
    q.locator('.k16-card h3').click();q.get_by_role('button',name='Editar tarjeta',exact=True).click();q.locator('#dialog-form input[name=title]').fill('Tarjeta renovada');q.locator('#dialog-form select[name=tone]').select_option('green');q.locator('#dialog-form button[type=submit]').click();q.locator('#modal').wait_for(state='hidden');html=q.evaluate('window.__test.getState().notes.at(-1).html');assert 'Tarjeta renovada' in html and '<b>Contenido original</b>' in html and 'k16-tone-green' in html
    q.evaluate("""()=>{const ed=document.querySelector('#editor');const img=document.createElement('img');img.src='data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/a1sAAAAASUVORK5CYII=';img.style.width='40%';(ed.querySelector('.k215-sheet')||ed).append(img)}""")
    q.locator('#editor img').click();q.get_by_role('slider',name='Ancho de imagen').fill('55');q.get_by_role('slider',name='Ancho de imagen').dispatch_event('change');assert 'width:55%' in q.evaluate('window.__test.getState().notes.at(-1).html')
    assert not errors,errors
    print('PASS: edición de cuaderno, portada, icono, persistencia, columnas, tarjetas y conservación de formato. Almacenamiento simulado.');b.close()
