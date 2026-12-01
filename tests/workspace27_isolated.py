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
    q.locator('[data-action="onboard-finish"]').click();q.locator('.k16-book-item').wait_for();assert q.locator('.k16-book-item').count()==1
    q.locator('.k27-shelf [data-action=add-folder]').click();q.locator('#k16-subject-name').fill('Medicina');q.locator('[data-k27-symbol="🫀"]').click();q.locator('#dialog-form button[type=submit]').click();q.locator('.k27-shelf').get_by_text('Medicina',exact=True).wait_for()
    parent=q.evaluate("window.__test.getState().folders.find(f=>f.name==='Medicina').id")
    q.locator('.k27-shelf [data-action=k27-add-sub][data-id="'+parent+'"]').click();q.locator('#k16-subject-name').fill('Cardiología');q.locator('#dialog-form button[type=submit]').click();q.locator('#modal').wait_for(state='hidden');q.locator('.k27-shelf [data-action=k27-tree-toggle][data-id="'+parent+'"]').click();q.locator('.k27-shelf').get_by_text('Cardiología',exact=True).wait_for()
    child=q.evaluate("window.__test.getState().folders.find(f=>f.name==='Cardiología')");assert child['parentId']==parent
    q.locator('.k27-shelf [data-action=open-subject][data-id="'+child['id']+'"]').click();q.locator('h1').get_by_text('Cardiología',exact=True).wait_for();q.evaluate("window.__test.action('new-note')");q.locator('#editor').fill('Apunte conservado');q.evaluate('window.__test.commitEditor()');assert q.evaluate("window.__test.getState().notes.at(-1).folder")==child['id']
    q.evaluate("window.__test.go('home')");q.locator('[data-action=k27-home-settings]').click();q.locator('[name=schedule]').check();q.locator('[name=scheduleMode]').select_option('week');q.locator('#dialog-form button[type=submit]').click();q.locator('.k27-schedule.week').wait_for()
    q.locator('[data-action=k27-routines]').click();q.locator('[data-action=k27-routine-add]').click();q.locator('[name=title]').fill('Repasar');q.locator('[name=day]').last.check();q.locator('[name=day]').nth(5).check();q.locator('#dialog-form button[type=submit]').click();q.locator('#modal').wait_for(state='hidden');q.locator('[data-action=k27-routines]').click();q.locator('[data-action=k27-routine-toggle]').first.click();assert '1 de 1' in q.locator('#modal').inner_text();q.locator('#modal [data-action=close]').click()
    q.locator('[data-action=k27-notices]').click();q.locator('#modal').get_by_text('Kundari v0.27.1 instalada',exact=False).wait_for();q.locator('[data-action=k27-mark-read]').click();q.screenshot(path='/mnt/data/Kundari-v0.27.1-regression-inicio.png')
    q.evaluate("window.__test.go('kairumi')");q.locator('[data-kp=compose-options]').click();im=Image.new('RGB',(420,180),'#f6f2ea');draw=ImageDraw.Draw(im);draw.text((18,18),'IMAGEN DE PRUEBA',fill='#5a0f14');draw.line([(20,100),(100,100),(120,75),(135,145),(155,40),(180,100),(400,100)],fill='#5a0f14',width=3);buf=io.BytesIO();im.save(buf,format='PNG');q.locator('#k27-image').set_input_files({'name':'imagen.png','mimeType':'image/png','buffer':buf.getvalue()});q.locator('.k27-attach-preview').wait_for();q.locator('#kpi-input').fill('Describe esta imagen');q.locator('[data-kp=web-toggle]').click();q.locator('#kpi-form button[type=submit]').click();q.locator('.k27-source-links a').wait_for();assert q.evaluate('window.__requests[0].webQuery')=='Describe esta imagen';assert q.evaluate('!!window.__requests[0].image');q.locator('[data-kp=chat-search]').click();q.locator('#k27-chat-search').fill('Texto revisado');assert q.locator('.kpi-message.user').is_hidden();q.locator('[data-kp=chat-search]').click();q.locator('[data-kp=compose-options]').click();q.locator('#k27-document').set_input_files({'name':'guia.txt','mimeType':'text/plain','buffer':b'Contenido autorizado de prueba'});q.locator('.k27-attach-preview').get_by_text('guia.txt',exact=False).wait_for();q.locator('#kpi-input').fill('Resume el archivo');q.locator('#kpi-form button[type=submit]').click();q.wait_for_function("window.__requests.some(r=>r.intent?.source?.includes('Contenido autorizado de prueba'))");q.locator('.kpi-message.assistant').last.wait_for();q.locator('[data-kp=web-toggle]').wait_for();q.evaluate('window.scrollTo(0,0)');q.screenshot(path='/mnt/data/Kundari-v0.27.1-regression-chat.png')
    assert not errors,errors
    print('PASS: estantería, subcuaderno, iconos, nota vinculada, Inicio, horario, rutinas, avisos, imagen, web y búsqueda en chat. Almacenamiento y proveedores simulados.');b.close()
