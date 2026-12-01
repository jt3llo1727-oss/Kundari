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
    q.evaluate("""()=>{const s=window.__test.getState();s.profile.name='Estudiante';s.profile.home27={recent:true,day:true,books:true,progress:true,pet:false};for(const [id,name,color] of [['card','Cardiología','#963c49'],['neuro','Neurología','#8070ac'],['urg','Urgencias','#db995d']])s.folders.push({id,name,color,bookCover:{color,spine:'#652631',symbol:'line-pulse',pattern:'plain'}});for(const [i,title,folder] of [[1,'Fisiología cardíaca','card'],[2,'Pares craneales','neuro'],[3,'Gasometría arterial','urg']])s.notes.push({...structuredClone(s.notes[0]),id:'preview-'+i,title,folder,updated:Date.now()+i});const d=new Date(),day=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');s.tasks=[{id:'t1',title:'Repasar fisiología cardíaca',date:day,time:'',done:false},{id:'t2',title:'Preparar tarjetas de neurología',date:day,time:'',done:false}];s.routines27={items:[{id:'r1',title:'Rutina de estudio',time:'00:00',days:[(d.getDay()+6)%7]}],done:{}};window.__test.go('home')}""")
    q.locator('.topbar [data-action=k27-notices]').click();assert q.locator('.k288-notice').count()==4
    q.wait_for_timeout(300);q.screenshot(path='/mnt/data/Kundari-v0.28.8-notificaciones.png',animations='disabled')
    q.locator('[data-action=k288-filter][data-id=important]').click();assert q.locator('.k288-notice').count()==3
    q.locator('[data-action=k288-read-one]').first.click();assert q.locator('.k288-notice.unread').count()==2
    q.locator('[data-action=k288-snooze]').first.click();assert q.locator('.k288-notice').count()==2
    q.locator('[data-action=k288-filter][data-id=versions]').click();assert q.locator('.k288-notice').count()==1
    q.locator('[data-action=k27-mark-read]').click();assert q.locator('.k288-notice.unread').count()==0;assert q.locator('#k27-unread').inner_text()==''
    q.locator('.k288-notices [data-action=close]').click();assert not q.locator('#modal').is_visible()
    q.set_viewport_size({'width':390,'height':844});q.locator('.mobilebar [data-action=k27-notices]').click();assert q.locator('.k288-notice').count()==3;assert q.locator('#modal').bounding_box()['width']<=390;assert q.evaluate('document.querySelector("#modal").scrollWidth<=document.querySelector("#modal").clientWidth+1')
    q.wait_for_timeout(300);q.screenshot(path='/mnt/data/Kundari-v0.28.8-notificaciones-movil.png',animations='disabled')
    q.locator('.k288-notices [data-action=k27-notice-settings]').click();assert q.get_by_text('Preferencias de notificaciones',exact=True).is_visible();assert not errors,errors
    print('PASS: 3 filtros, lectura individual y total, contador, posponer, reapertura móvil y preferencias; Chromium con almacenamiento simulado.');b.close()
