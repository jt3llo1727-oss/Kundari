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
    q.evaluate("""()=>{const s=window.__test.getState();s.profile.name='Estudiante';s.profile.home27={recent:true,day:true,books:true,progress:false,pet:false,tasks:true,flash:true};s.folders.push({id:'card',name:'Cardiología',color:'#963c49'},{id:'neuro',name:'Neurología',color:'#8070ac'},{id:'sub',name:'ECG',parentId:'card',color:'#963c49'});for(const [id,title,folder,html] of [['a','Fisiología cardíaca','card','<h2>Gasto cardíaco</h2><p>Frecuencia por volumen sistólico.</p>'],['b','Electrocardiograma','card','<p>Intervalo PR normal de 120 a 200 ms.</p>'],['c','Arritmias','card','<p>Ritmos irregulares.</p><p>El análisis comienza con el ritmo.</p>'],['d','Pares craneales','neuro','<p>Exploración neurológica.</p>'],['e','Bloqueos','sub','<p>Bloqueo AV de primer grado.</p>']])s.notes.push({...structuredClone(s.notes[0]),id,title,folder,html,updated:Date.now()+id.charCodeAt(0),favorite:false});window.__test.go('home')}""")
    # Rich sample content is injected for this browser test only, never in the delivered app.
    heart='data:image/webp;base64,'+base64.b64encode((root/'assets/cardiologia.webp').read_bytes()).decode()
    brain='data:image/webp;base64,'+base64.b64encode((root/'assets/neurologia.webp').read_bytes()).decode()
    q.evaluate("""([heart,brain])=>{const s=window.__test.getState(),by=id=>s.notes.find(n=>n.id===id);by('a').html='<h2>Gasto cardíaco</h2><p>Frecuencia por volumen sistólico.</p><div style="background-color:#f4e4e6;color:#7f2638"><strong>GC = FC × VS</strong></div><h3>Ciclo cardíaco</h3><ul><li>Sístole ventricular</li><li>Diástole ventricular</li></ul><img src="'+heart+'"><p>El flujo depende del gradiente de presión.</p>';by('a').flexPreviewStyle='immersive';by('a').appearance={accent:'#963c49'};by('b').html='<h2>Intervalos y segmentos</h2><table><thead><tr><th>Medida</th><th>Valor normal</th></tr></thead><tbody><tr><td>PR</td><td>120–200 ms</td></tr><tr><td>QRS</td><td>&lt;120 ms</td></tr></tbody></table><p><strong>Interpretación sistemática:</strong> ritmo, frecuencia, eje.</p>';by('c').html='<h2>Ritmos irregulares</h2><p><strong>El análisis comienza con el ritmo.</strong></p><blockquote>Valorar estabilidad clínica.</blockquote><h3>Clasificación</h3><ol><li>Bradiarritmias</li><li>Taquiarritmias</li></ol>';by('c').flexPreviewStyle='fill';by('c').personalCover={color:'#963c49',pattern:'plain',symbol:'medical'};by('d').html='<h2>Exploración neurológica</h2><img src="'+brain+'"><ol><li>Olfatorio</li><li>Óptico</li><li>Oculomotor</li></ol>';by('d').appearance={accent:'#635184',paper:'cream'};by('d').flexPreviewStyle='immersive';by('e').html='<h2>Bloqueo AV de primer grado</h2><p>Intervalo PR prolongado.</p><div style="background-color:#f2e0cc"><strong>PR &gt; 200 ms</strong></div><p>Conducción 1:1.</p>';window.__test.go('home')}""",[heart,brain])
    def home_view(page,mode):
        page.locator('[data-action=k27-home-settings]').click()
        page.locator(f'[name=bookView][value={mode}]').check()
        page.locator('[name=galleryMode]').select_option(mode)
        page.locator('#dialog-form button[type=submit]').click()
        page.locator(f'.subject-grid.k289-{mode}').wait_for()
    def menu(page):
        summary=page.locator('.kw-view-menu summary').first
        if not page.locator('.kw-view-menu').first.evaluate('(e)=>e.open'): summary.click()
    def view(page,mode):
        menu(page);page.locator(f'.k2810-toolbar [data-id={mode}]').first.click()
    for mode in ['grid','cards','list','mosaic','table','folders']:
        home_view(q,mode)
    home_view(q,'cards');assert q.locator('.k2810-gallery .k2810-preview').filter(has_text='Gasto cardíaco').count()==1
    assert q.locator('.k2810-gallery [data-flex-note=b] .kw-document-body table').count()==1
    assert q.locator('.k2810-gallery [data-flex-note=d] .kw-photo').count()==1
    assert q.locator('.k2810-gallery [data-flex-note=a] .kw-document-body strong').count()>0
    q.locator('.k2810-gallery').scroll_into_view_if_needed();q.screenshot(path='/mnt/data/Kundari-Biblioteca-Inicio.png',full_page=True)
    q.locator('.k16-book-button[data-id=card]').click();view(q,'cards');assert q.locator('#note-results .k2810-cards').count()==1
    menu(q);q.locator('[data-flex-setting=size]').select_option('small');assert q.locator('#note-results .k2810-size-small').count()==1
    q.locator('[data-flex-note=a]').hover();q.locator('[data-flex-note=a] [data-action=flex-appearance]').click();q.locator('[name=previewStyle]').select_option('document');q.locator('#dialog-form button[type=submit]').click();assert q.locator('[data-flex-note=a] .kw-style-document').count()==1
    q.locator('[data-flex-note=a]').hover();q.locator('[data-flex-note=a] [data-action=flex-tags]').click();q.locator('[name=tags]').fill('Fisiología, Examen');q.locator('#dialog-form button[type=submit]').click();q.locator('[data-flex-note=a] .k2810-tag').first.wait_for()
    q.locator('[data-flex-note=b]').hover();q.locator('[data-flex-note=b] [data-action=flex-tags]').click();q.locator('[name=tags]').fill('Fisiología');q.locator('#dialog-form button[type=submit]').click();q.locator('[data-flex-note=b] .k2810-tag').wait_for()
    menu(q);q.locator('[data-action=flex-options]').click();q.locator('[name=group]').check();q.locator('[name=date]').uncheck();q.locator('#dialog-form button[type=submit]').click();q.locator('.k2810-group').first.wait_for();assert q.locator('.k2810-group').count()==2
    q.locator('[data-flex-setting=tag]').select_option('Fisiología');assert q.locator('#note-results [data-flex-note]').count()==2
    # Native drag and drop between notes in same group.
    q.locator('[data-flex-note=a]').hover();q.locator('[data-flex-note=a] .k2810-handle').drag_to(q.locator('[data-flex-note=b]'));assert q.evaluate("window.__test.getState().profile.flexWorkspace['folder:card'].noteSort")=='manual'
    assert q.locator('#note-results [data-flex-note]').first.get_attribute('data-flex-note')=='a'
    q.locator('[data-flex-note=b]').hover();q.locator('[data-flex-note=b] [data-action=flex-pin]').click();assert q.locator('#note-results [data-flex-note]').first.get_attribute('data-flex-note')=='b'
    q.locator('[data-flex-setting=tag]').select_option('');view(q,'mosaic');assert q.locator('#note-results .k2810-mosaic').count()>0
    q.wait_for_timeout(250);assert q.locator('#note-results .k2810-mosaic').first.evaluate('(e)=>e.offsetHeight < Math.max(...[...e.children].map(x=>x.offsetHeight))+30');q.screenshot(path='/mnt/data/Kundari-Biblioteca-Mosaico.png',full_page=True)
    q.locator('.k16-book-button[data-id=sub]').click();view(q,'table');assert q.locator('#note-results .k2810-table').count()==1
    q.locator('.k27-book-link[data-id=neuro]').click();view(q,'list');assert q.locator('#note-results .k2810-list').count()==1
    q.locator('.k27-book-link[data-id=card]').click();assert q.locator('#note-results .k2810-mosaic').count()>0
    q.evaluate("window.__test.go('home')");assert q.locator('.k2810-favorites [data-flex-note=b]').count()==1
    q.locator('[data-flex-widget=flash] .k2810-handle').drag_to(q.locator('[data-flex-widget=tasks]'));assert q.locator('[data-flex-widget]').first.get_attribute('data-flex-widget')=='flash'
    q.locator('[data-flex-section=day]').hover();q.locator('[data-flex-section=day]>.k2810-handle').drag_to(q.locator('[data-flex-section=recent]'),target_position={'x':30,'y':20});assert q.evaluate("window.__test.getState().profile.home27.order.indexOf('day') < window.__test.getState().profile.home27.order.indexOf('recent')")
    q.locator('[data-action=k27-home-settings]').click();q.screenshot(path='/mnt/data/Kundari-Biblioteca-Personalizar.png');q.locator('#dialog-form button[type=submit]').click();q.wait_for_timeout(100)
    saved=q.evaluate('window.__snapshot');assert next(n for n in saved['notes'] if n['id']=='a')['flexPreviewStyle']=='document';q2=b.new_page(viewport={'width':390,'height':900});q2.on('pageerror',lambda e:errors.append(str(e)));setup(q2,saved);q2.locator('.k27-home').wait_for();assert q2.evaluate("window.__test.getState().profile.flexWorkspace['folder:card'].mode")=='mosaic';assert q2.evaluate("window.__test.getState().notes.find(n=>n.id==='b').favorite")
    for mode in ['cards','mosaic','table','folders']:
        home_view(q2,mode);assert q2.evaluate('document.documentElement.scrollWidth <= innerWidth+2'),mode
    assert not errors,errors
    print('PASS: seis vistas, vista previa real, tamaños, etiquetas, grupos, campos, favoritos, arrastre de apuntes/widgets/secciones, preferencias por subcuaderno, persistencia simulada y móvil.');b.close()
