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
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);q=b.new_page(viewport={'width':1440,'height':1000});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));setup(q)
    q.locator('[data-action="onboard-finish"]').click();q.locator('.k27-home').wait_for()
    q.evaluate("""()=>{const s=window.__test.getState();s.folders=[{id:'card',name:'Cardiología',color:'#963c49'},{id:'sub',name:'Electrocardiografía',color:'#963c49',parentId:'card'}];s.notes=[{id:'a',title:'Bloqueos cardíacos',folder:'sub',html:'<h2>Bloqueo AV</h2><p>Contenido original.</p>',updated:Date.now(),mode:'continuous'},{id:'b',title:'Bloqueo de segundo grado',folder:'sub',parentId:'a',html:'<p>Contenido de la segunda página.</p>',updated:Date.now()-1000,mode:'continuous'},{id:'c',title:'Arritmias',folder:'sub',html:'<p>Ritmo cardíaco.</p>',updated:Date.now()-2000,mode:'continuous',personalCover:{color:'#8064a2',symbol:'book',pattern:'grid'}}];window.__test.go('home')}""")
    q.evaluate("""()=>{const s=window.__test.getState();s.folders.push(...[['neuro','Neurología','#8070ac'],['urg','Urgencias','#b77c42'],['gas','Gastroenterología','#5c82a3'],['nut','Nutrición','#658e65'],['psi','Psiquiatría','#b87a9d']].map(([id,name,color])=>({id,name,color})));s.profile.home27={...s.profile.home27,order:['gallery','recent','books','progress','day'],gallery:true,recent:true,progress:false};window.__test.go('home')}""")
    assert q.locator('.k2810-home-section').evaluate_all("els=>els.slice(0,3).map(x=>x.dataset.flexSection)")==['day','progress','books']
    assert q.locator('.ks-recent-item,.k2810-gallery,.k2810-favorites,.ks-mini-page').count()==0
    assert q.locator('.subject-grid.k289-mosaic').count()==1
    for id,h in [('card','tall'),('neuro','short'),('urg','medium'),('gas','tall'),('nut','short')]:
        q.locator(f'[data-flex-subject={id}]').hover();q.locator(f'[data-flex-subject={id}] [data-action=kh-subject-height]').click();q.locator('[name=height]').select_option(h);q.locator('#dialog-form button[type=submit]').click();q.locator(f'[data-flex-subject={id}] .kh-height-{h}').wait_for()
    q.wait_for_timeout(200)
    assert q.locator('[data-flex-subject=card] .ks-art').bounding_box()['height']>q.locator('[data-flex-subject=neuro] .ks-art').bounding_box()['height']
    assert q.evaluate("window.__snapshot.profile.flexWorkspace.home.cardHeights['subject:card']")== 'tall'
    q.locator('[data-action=k27-home-settings]').click();assert q.locator('[name=galleryMode]').count()==0;q.locator('#dialog-form button[type=submit]').click();q.wait_for_timeout(200)
    q.screenshot(path='/mnt/data/Kundari-Inicio-Materias-Mosaico.png',full_page=True)
    q.locator('.ks-subject-item [data-action=open-subject]').first.click();q.locator('.ks-subject-item [data-action=open-subject]').first.click();q.locator('.kn-shelf-cover').first.wait_for();assert q.locator('.kn-shelf-cover').count()==2;assert q.locator('#note-results [data-flex-note=b]').count()==0
    assert q.get_by_role('heading',name='Cuadernos',exact=True).count()==1
    q.screenshot(path='/mnt/data/Kundari-Cuadernos-Tema.png',full_page=True)
    q.locator('[data-flex-note=a] [data-action=kn-open-book]').click();q.locator('.kn-book-detail').wait_for();assert q.locator('.kn-page-row').count()==2
    q.screenshot(path='/mnt/data/Kundari-Cuadernos-Paginas.png')
    q.locator('[data-action=kn-open-page][data-id=b]').click();q.locator('#editor').wait_for();assert q.locator('#editor').inner_text()=='Contenido de la segunda página.'
    q.locator('.sidebar [data-action=kn-new-page]').click();q.locator('[name=title]').fill('Bloqueo completo');q.locator('#dialog-form button[type=submit]').click();q.wait_for_function("document.querySelector('#note-title')?.value==='Bloqueo completo'")
    assert q.evaluate("window.__test.getState().notes.find(n=>n.title==='Bloqueo completo').parentId")=='a';q.locator('.sidebar [data-action=kn-open-book]').click();assert q.locator('.kn-page-row').count()==3
    q.locator('.kn-book-detail [data-action=kn-cover]').click();q.locator('[name=name]').fill('Cuaderno de bloqueos');q.locator('[name=pattern]').select_option('composition');q.locator('[name=color]').fill('#78415a');q.locator('#dialog-form button[type=submit]').click();q.wait_for_timeout(150)
    assert q.evaluate("window.__test.getState().notes.find(n=>n.id==='a').bookCover.pattern")=='composition';assert q.evaluate("window.__test.getState().notes.find(n=>n.id==='a').title")=='Bloqueos cardíacos'
    q.evaluate("()=>{const d=document.querySelector('.k282-all-books');if(d)d.open=true;}");q.locator('.k27-book-link[data-id=sub]').click();assert q.locator('.kn-shelf-cover').count()==2;assert 'Cuaderno de bloqueos' in q.locator('[data-flex-note=a]').inner_text();q.screenshot(path='/mnt/data/Kundari-Cuadernos-Tema.png',full_page=True)
    q.locator('[data-action=kn-new-book]').click();q.locator('[name=title]').fill('ECG práctico');q.locator('[name=first]').fill('Eje eléctrico');q.locator('#dialog-form button[type=submit]').click();q.wait_for_function("document.querySelector('#note-title')?.value==='Eje eléctrico'");assert q.evaluate("window.__test.getState().notes.find(n=>n.title==='Eje eléctrico').notebookTitle")=='ECG práctico'
    q.evaluate("()=>{const d=document.querySelector('.k282-all-books');if(d)d.open=true;}");q.locator('.k27-book-link[data-id=sub]').click();assert q.locator('.kn-shelf-cover').count()==3
    q.locator('.kw-view-menu summary').first.click();q.locator('.kw-view-menu [data-id=cards]').first.click();assert q.locator('#note-results .kw-document-stage').count()==3
    q.wait_for_timeout(200);saved=q.evaluate('window.__snapshot');assert next(n for n in saved['notes'] if n['id']=='a')['html']=='<h2>Bloqueo AV</h2><p>Contenido original.</p>';assert next(n for n in saved['notes'] if n['id']=='a')['notebookTitle']=='Cuaderno de bloqueos'
    q2=b.new_page(viewport={'width':390,'height':844});q2.on('pageerror',lambda e:errors.append(str(e)));setup(q2,saved);q2.locator('.ks-subject-item [data-action=open-subject]').first.click();q2.locator('.ks-subject-item [data-action=open-subject]').first.click();assert q2.locator('#note-results [data-flex-note]').count()==3;assert q2.evaluate('document.documentElement.scrollWidth <= innerWidth+2');assert not errors,errors
    print('PASS: inicio prioritario, sin apuntes, tamaños persistidos, cuadernos físicos, páginas existentes y nuevas, portada independiente, creación, editor original, galería, datos conservados y móvil con almacenamiento simulado');b.close()
