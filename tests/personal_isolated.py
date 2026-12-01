"""Isolated browser UI: Kairumi chat UI, simulated browser storage and mocked Ollama."""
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
    q.evaluate('''()=>{window.__blobs=new Map();window.__local=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>window.__local.get(k)??null,setItem:(k,v)=>window.__local.set(k,v),removeItem:k=>window.__local.delete(k)}})}''');q.evaluate('(async()=>{'+code+'})()')
    q.locator('[data-action="onboard-finish"]').click();q.evaluate('window.__loadFixture()')
    q.on('dialog',lambda d:d.accept())
    q.evaluate("""()=>{window.__requests=[];window.fetch=async(url,opts)=>{if(url.endsWith('/status'))return new Response(JSON.stringify({configured:true,model:'modelo-prueba'}));const kind=url.split('/').at(-1),body=JSON.parse(opts.body);window.__requests.push([kind,body]);return new Response(JSON.stringify(kind==='memory'?{items:body.text.includes('Estudio Medicina.')?[{category:'perfil',text:'Estudio Medicina.'}]:[]}:{text:(body.messages.length>1?'Podemos empezar por los conceptos esenciales y luego repasar con preguntas.':body.messages[0].content.includes('Estudio Medicina.')?'¡Hola! Podemos estudiar con tablas comparativas. <script>sin ejecutar</script>':'¡Claro! Podemos organizar el repaso en tablas comparativas, como prefieres.'),truncated:false}));}}""")
    def capture(path):
        import mimetypes
        for im in q.locator('img[src^="assets/"]').element_handles():
            f=root/im.get_attribute('src')
            if f.is_file():im.evaluate('(e,u)=>e.src=u','data:'+(mimetypes.guess_type(f)[0] or 'image/png')+';base64,'+base64.b64encode(f.read_bytes()).decode())
        q.evaluate('window.scrollTo(0,0)');q.screenshot(path=path)
    q.evaluate('window.__test.go("kairumi")');q.get_by_text('● modelo-prueba').wait_for()
    q.locator('[data-kp="tab"][data-id="memory"]').click();q.locator('#kpi-memory-mode').select_option('auto');q.locator('#kpi-tone').select_option('cercana');q.locator('[data-kp="tab"][data-id="chat"]').click()
    q.locator('#kpi-input').fill('Me gustan las tablas comparativas. Estudio Medicina.');q.locator('#kpi-form button[type=submit]').click();q.get_by_text('recuerdo(s) por revisar',exact=False).wait_for();q.locator('#kpi-form button[type=submit]').wait_for()
    assert q.evaluate('window.__requests')[0][0]=='chat' and q.evaluate('window.__requests')[0][1]['tone']=='cercana' and q.evaluate('window.__requests')[0][1]['memories']==[]
    assert q.locator('.kpi-message script').count()==0
    q.locator('[data-kp="tab"][data-id="memory"]').click();q.get_by_text('Prefiere tablas comparativas.',exact=True).wait_for();q.get_by_text('Estudio Medicina.',exact=True).wait_for();q.locator('[data-kp="approve"]').click();capture('/tmp/k214-personal-regression-memoria.png')
    q.locator('[data-kp="tab"][data-id="chat"]').click();q.locator('[data-kp="new"]').click();q.locator('#kpi-input').fill('Ayúdame a estudiar.');q.locator('#kpi-form button[type=submit]').click();q.locator('#kpi-form button[type=submit]').wait_for()
    chat_requests=[d for k,d in q.evaluate("window.__requests") if k=='chat'];assert 'Prefiere tablas comparativas.' in chat_requests[-1]['memories'];assert 'Estudio Medicina.' in chat_requests[-1]['memories']
    q.locator('#kpi-input').fill('¿Cómo empezamos?');q.locator('#kpi-form button[type=submit]').click();q.locator('#kpi-form button[type=submit]').wait_for();assert len([d for k,d in q.evaluate("window.__requests") if k=='chat'][-1]['messages'])==3
    capture('/tmp/k214-personal-regression-vista.png')
    before=q.evaluate('localStorage.getItem("kundari.kairumi.personal.v1")');q.locator('[data-kp="temporary"]').click();q.locator('#kpi-input').fill('Mensaje privado temporal');q.locator('#kpi-form button[type=submit]').click();q.locator('#kpi-form button[type=submit]').wait_for();last=[d for k,d in q.evaluate("window.__requests") if k=='chat'][-1];assert last['temporary'] and not last['memories'] and len(last['messages'])==1;assert before==q.evaluate('localStorage.getItem("kundari.kairumi.personal.v1")')
    q.evaluate('window.__test.go("home");window.__test.go("kairumi")');q.get_by_text('● modelo-prueba').wait_for();assert q.locator('.kpi-history-row').count()==2;assert 'Mensaje privado temporal' not in q.locator('.kpi-messages').inner_text();q.locator('[data-kp="companion"]').click();q.locator('#kpi-input').fill('Hola Kiremi');q.locator('#kpi-form button[type=submit]').click();q.locator('#kpi-form button[type=submit]').wait_for();assert [d for k,d in q.evaluate("window.__requests") if k=='chat'][-1]['companion']
    q.locator('[data-kp="tab"][data-id="memory"]').click();q.locator('[data-kp="clear-all"]').click();assert q.evaluate('localStorage.getItem("kundari.kairumi.personal.v1")') is None;assert q.locator('.kpi-history-row').count()==0
    assert not errors,errors
    print('PASS: simulated storage; mocked Ollama; multi-turn chat, automatic preference, approved memory, cross-chat recall, private session, remount, Kiremi and deletion.')
    b.close()
