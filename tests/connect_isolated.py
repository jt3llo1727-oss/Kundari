"""First Experience UI with mock storage; actual UI modules."""
from pathlib import Path
import re, json, base64, io, zipfile, xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'public'
modules=['connect-model','connect','first-experience','audio-learning-model','audio-learning','learning-model','learning','market-model','market','academic-model','academic','personalization','study-model','study-center','audio-model','audio-studio','ink-model','ink-studio','craft-tools','free-canvas','word-tools','billing','library-model','library','creative','fonts','reliability','model','editor-tools','docx-export','document-exchange','print-preview','ferret-rig','animal-rigs','ferret-sprites','chameleon-sprites','raccoon-sprites','cerberus-sprites','pet-motion','kairumi-model','kairumi','kairumi-intent','interactive-blocks','kairumi-core','kairumi-personal']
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
def setup(q, saved=None):
    q.set_default_timeout(5000)
    q.set_content('<style>'+ (root/'styles.css').read_text()+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>')
    code='const modules={};\n'+'\n'.join('modules['+json.dumps(n)+']=(()=>{'+bundle(n)+'})();' for n in modules)
    code+='\nmodules.storage={load:async()=>structuredClone(window.__snapshot),save:async v=>{window.__snapshot=structuredClone(v)},putBlob:async()=>{},getBlob:async()=>new Blob([new Uint8Array([82,73,70,70,36,0,0,0,87,65,86,69,102,109,116,32,16,0,0,0,1,0,1,0,64,31,0,0,128,62,0,0,2,0,16,0,100,97,116,97,0,0,0,0])],{type:"audio/wav"}),delBlob:async()=>{},replaceAll:async v=>{window.__snapshot=structuredClone(v)}};'
    app=(root/'app.js').read_text();app=re.sub(r"import\s*\{([^}]+)\}\s*from\s*'\./([^']+)\.js';",lambda m:'const {'+m[1]+'}=modules['+json.dumps(m[2])+'];',app)
    app=app.replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
    # Inline the official static assets for screenshots only, since HTTP navigation is blocked here.
    for path,mime in [('assets/books.svg','image/svg+xml'),('assets/logo-referencia.png','image/png'),('assets/icon-192.png','image/png')]:
        app=app.replace(path,'data:'+mime+';base64,'+base64.b64encode((root/path).read_bytes()).decode())
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,commitEditor,action,sanitize,k216InsertBlock};'
    q.evaluate("""saved=>{window.__snapshot=saved;window.__requests=[];window.fetch=async(url,opts)=>{if(url.endsWith('/status'))return new Response(JSON.stringify({configured:true,model:'modelo-prueba'}));const body=JSON.parse(opts.body);window.__requests.push(body);return new Response(JSON.stringify({text:'Texto revisado',truncated:false}));};window.__local=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>window.__local.get(k)??null,setItem:(k,v)=>window.__local.set(k,v),removeItem:k=>window.__local.delete(k)}})}""",saved)
    q.evaluate('(async()=>{'+code+'})()')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);q=b.new_page(viewport={'width':1440,'height':1000});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));setup(q)
    q.locator('[data-action="onboard-finish"]').click();q.locator('.k16-book-item').wait_for();assert q.locator('.k16-book-item').count()==1
    q.evaluate("""()=>{window.fetch=async (url,opts={})=>{const response=x=>new Response(JSON.stringify(x));if(url.endsWith('/status'))return response({account:{email:'piloto@example.test'},configured:true,model:'modelo-prueba'});if(url.endsWith('/overview'))return response({ideas:[{id:'a',app:'Kundari',title:'Más voces para los apuntes',description:'Me gustaría escoger voces diferentes.',category:'Idea',status:'En evaluación',public:true,votes:2,voted:false,mine:false}],orgs:[],invitations:[],quotes:[],resources:[],admin:false});if(url.endsWith('/vote'))return response({ideas:[{id:'a',app:'Kundari',title:'Más voces para los apuntes',description:'Me gustaría escoger voces diferentes.',category:'Idea',status:'En evaluación',public:true,votes:3,voted:true,mine:false}],orgs:[],invitations:[],quotes:[],resources:[],admin:false});throw Error('Ruta no simulada: '+url)}}""")
    q.evaluate("window.__test.go('connect')");q.get_by_text('Más voces para los apuntes').wait_for();q.screenshot(path='/mnt/data/Kundari-v0.23-voice.png');q.locator('[data-k23-vote]').click();q.get_by_text('↑ 3 · Quitar voto').wait_for();q.locator('[data-k23-tab="plans"]').click();q.locator('#k23-quote').wait_for();assert '79,900' in q.locator('#k23-quote').inner_text();q.locator('[name="seats"]').fill('500');assert '349,500' in q.locator('#k23-quote').inner_text();q.screenshot(path='/mnt/data/Kundari-v0.23-planes.png');q.evaluate("window.__test.go('settings')");assert q.locator('[data-k23-symbol]').count()==6;q.locator('[data-k23-symbol="llama"]').click();assert q.evaluate('window.__test.getState().profile.uiIcon')=='llama';q.locator('[data-k23-color="iconBackground"][data-value="#25201c"]').click();assert q.evaluate('window.__test.getState().profile.iconBackground')=='#25201c';q.locator('[data-k23-reset]').click();assert q.evaluate('window.__test.getState().profile.uiIcon')=='original';q.locator('#k23-icons').scroll_into_view_if_needed();q.locator('#k23-icons').screenshot(path='/mnt/data/Kundari-v0.23-iconos.png');assert not errors,errors;print('PASS: inicio limpio, navegación, votos UI, cotizador reactivo, iconos y restauración. Servidor y almacenamiento simulados.');b.close()
