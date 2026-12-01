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
    q.evaluate("""()=>{const s=window.__test.getState();s.profile.home27={recent:true,day:true,books:true,progress:false,pet:false,gallery:false,bookView:'grid',layout:'single',order:['recent','books','gallery','day','progress','schedule','widgets','favorites','pet']};s.folders=[{id:'card',name:'Cardiología',color:'#a1394a'},{id:'neuro',name:'Neurología',color:'#8064a2'},{id:'urg',name:'Urgencias',color:'#bf7840'},{id:'gastro',name:'Gastroenterología',color:'#547ca1'},{id:'nutri',name:'Nutrición',color:'#6a905d'},{id:'psiq',name:'Psiquiatría',color:'#b86e8d'},{id:'sub',name:'Electrocardiografía',color:'#a1394a',parentId:'card'}];s.notes=[['a','Bloqueos','sub'],['b','Pares craneales','neuro'],['c','Gasometría arterial','urg'],['d','Motilidad esofágica','gastro'],['e','Evaluación nutricional','nutri'],['f','Depresión','psiq'],['g','Ciclo cardíaco','card']].map(([id,title,folder],i)=>({id,title,folder,html:'<h2>'+title+'</h2><p>Apunte de ejemplo.</p>',updated:Date.now()-i*60000,favorite:false,mode:'continuous'}));window.__test.go('home')}""")
    q.locator('.ks-subject-item').first.wait_for();assert q.locator('.ks-subject-item').count()==6;assert q.locator('.ks-recent-item').count()==4;assert q.locator('.ks-subject-item').first.locator('small').inner_text().startswith('2 apuntes');assert 'Mis materias' in q.locator('.k27-shelf').inner_text()
    q.screenshot(path='/mnt/data/Kundari-Materias-Inicio.png',full_page=True)
    q.locator('[data-action=k27-home-settings]').click();q.locator('[name=recentView]').select_option('thumbnails');q.locator('#dialog-form button[type=submit]').click();assert q.locator('.ks-recent-thumb').count()==4
    q.locator('[data-action=k27-home-settings]').click();q.locator('[name=recentView]').select_option('list');q.locator('#dialog-form button[type=submit]').click();assert q.locator('.ks-recent-thumb').count()==0
    q.locator('.ks-recent-item').first.hover();q.locator('.ks-recent-star').first.click();assert q.locator('.ks-recent-star').first.get_attribute('aria-pressed')=='true'
    q.locator('.ks-subject-item [data-action=open-subject]').first.click();assert q.get_by_role('heading',name='Cardiología',exact=True).count()==1;assert q.get_by_role('heading',name='Temas',exact=True).count()==1
    q.screenshot(path='/mnt/data/Kundari-Materias-Tema.png',full_page=True)
    q.locator('.ks-subject-item [data-action=open-subject]').first.click();assert q.get_by_role('heading',name='Electrocardiografía',exact=True).count()==1
    q.evaluate("window.__test.go('home')");q.wait_for_timeout(100);saved=q.evaluate('window.__snapshot');assert next(n for n in saved['notes'] if n['id']=='a')['favorite']
    q2=b.new_page(viewport={'width':390,'height':844});q2.on('pageerror',lambda e:errors.append(str(e)));setup(q2,saved);q2.locator('.ks-subject-item').first.wait_for();assert q2.locator('.ks-recent-star').first.get_attribute('aria-pressed')=='true';assert q2.evaluate('document.documentElement.scrollWidth <= innerWidth+2')
    assert not errors,errors;print('PASS: materias y temas, navegación, 4 recientes, conteo jerárquico, favorito y persistencia simulada, móvil');b.close()
