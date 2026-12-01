"""Isolated browser UI: simulated account transport and storage, real production interface."""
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
    code+='\nmodules.storage={load:async()=>null,save:async v=>{window.__snapshot=structuredClone(v)},putBlob:async(id,b)=>window.__blobs.set(id,b),getBlob:async id=>window.__blobs.get(id),delBlob:async()=>{},replaceAll:async()=>{}};'
    app=(root/'app.js').read_text();app=re.sub(r"import\s*\{([^}]+)\}\s*from\s*'\./([^']+)\.js';",lambda m:'const {'+m[1]+'}=modules['+json.dumps(m[2])+'];',app)
    # about:blank has no service worker access; do not invoke registration in this harness.
    app=app.replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
    app+='\n'+(root.parent/'tests'/'demo-fixture.js').read_text().replace('if(state.notes.length||state.folders.length){toast(\'El ejemplo solo se carga en un espacio vacío.\');return;}','state.notes=[];state.folders=[];state.profile.pet=\'Hurón\';state.profile.marketExamples=true;')+'\nwindow.__loadFixture=loadDemo;'
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,measurePages,buildDocx,pageLayout,getNote:note,commitEditor};'
    q.evaluate('window.__blobs=new Map()');q.evaluate('(async()=>{'+code+'})()')
    q.locator('[data-action="onboard-finish"]').click();q.evaluate('window.__loadFixture()');q.evaluate('window.__test.go("settings")')
    q.on('dialog',lambda d:d.accept())
    q.evaluate("""()=>{window.__remote={account:null,revision:null,updated:null,backup:null};window.fetch=async(url,opt={})=>{const p=url.split('/').pop(),m=opt.method||'GET',d=opt.body?JSON.parse(opt.body):{};let r=window.__remote,out={};if(p==='status')out={account:r.account,mode:'local'};else if(p==='register'||p==='login'){r.account={email:d.email};out={account:r.account};}else if(p==='logout'){r.account=null;out={account:null};}else if(p==='meta')out={revision:r.revision,updated:r.updated};else if(p==='snapshot'&&m==='PUT'){r.backup=d.backup;r.revision='test-revision';r.updated=new Date().toISOString();out={revision:r.revision};}else if(p==='snapshot'&&m==='GET')out=r;else if(p==='snapshot'&&m==='DELETE'){r.revision=null;r.backup=null;out={};}return new Response(JSON.stringify(out),{status:200});};}""")
    q.get_by_role('button',name='Abrir cuenta y sincronización').click();q.locator('#account-email').fill('piloto@example.test');q.locator('#account-password').fill('demo-password-123456');q.get_by_role('button',name='Crear cuenta',exact=True).click();q.get_by_text('Sesión iniciada',exact=True).wait_for();assert q.get_by_role('button',name='Recuperar copia').is_disabled();q.get_by_role('button',name='Enviar copia local').click();q.get_by_text('Copia guardada en el servidor.',exact=True).wait_for();assert q.evaluate('window.__remote.backup.state.notes.length')>0
    for im in q.locator('img[src^="assets/"]').element_handles():
        f=root/im.get_attribute('src')
        if f.is_file():
            import mimetypes
            im.evaluate('(e,u)=>e.src=u','data:'+(mimetypes.guess_type(f)[0] or 'image/png')+';base64,'+base64.b64encode(f.read_bytes()).decode())
    q.screenshot(path='/mnt/data/Kundari-v0.10-vista.png')
    q.get_by_role('button',name='Recuperar copia').click();q.get_by_text('Respaldo restaurado',exact=True).wait_for();q.evaluate('window.__test.go("settings")');q.get_by_role('button',name='Abrir cuenta y sincronización').click();q.get_by_role('button',name='Eliminar copia del servidor').click();q.get_by_text('Copia del servidor eliminada.',exact=True).wait_for();q.get_by_role('button',name='Cerrar sesión').click();q.locator('#account-email').wait_for();assert not errors,errors
    print('PASS: interfaz de cuenta, envío, recuperación, eliminación y cierre; transporte y almacenamiento simulados.')
    b.close()
