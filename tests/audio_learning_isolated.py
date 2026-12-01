"""Audio Learning UI; speech synthesis, Ollama and storage mocked."""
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
    q.evaluate("""()=>{window.__utterances=[];window.__requests=[];window.__lastUtterance=null;Object.defineProperty(window,'speechSynthesis',{value:{getVoices:()=>[{voiceURI:'a',name:'Voz A',lang:'es-MX',localService:true},{voiceURI:'b',name:'Voz B',lang:'es-ES',localService:true}],speak:u=>{window.__utterances.push([u.text,u.voice?.voiceURI,u.rate]);window.__lastUtterance=u},cancel:()=>{},pause:()=>{},resume:()=>{},addEventListener:()=>{},removeEventListener:()=>{}}});window.SpeechSynthesisUtterance=class{constructor(text){this.text=text}};window.fetch=async(url,opts)=>{if(url.endsWith('/status'))return new Response(JSON.stringify({voices:[{id:'es',label:'Voz A'},{id:'es+f3',label:'Voz B'}]}));window.__requests.push(JSON.parse(opts.body));if(url.endsWith('/podcast'))return new Response(JSON.stringify({segments:JSON.parse(opts.body).mode==='duo'?[{speaker:0,text:'Primera voz.'},{speaker:1,text:'Segunda voz.'}]:[{speaker:0,text:'Una voz.'}]}));const w=new Uint8Array(512);const d=new DataView(w.buffer);d.setUint32(0,0x52494646);d.setUint32(8,0x57415645);d.setUint32(40,468,true);return new Response(w,{headers:{'Content-Type':'audio/wav'}})};const s=window.__test.getState();s.profile.pet='Sin mascota';s.notes.push({id:'al-test',title:'Fisiología cardiovascular',folder:s.folders[0].id,html:'<p>El corazón impulsa la sangre. ECG y frecuencia cardíaca.</p><p>'+('El gasto cardíaco depende de la frecuencia y del volumen sistólico. '.repeat(8))+'</p>',updated:Date.now(),mode:'continuous'});window.__test.openNote('al-test')}""")
    q.locator('#editor').wait_for();source=q.locator('#editor').inner_text();q.locator('[data-action="audio-learning"]').click();q.locator('[data-al="prepare"]').click();assert q.locator('#al-material').input_value()==source;assert ''.join(q.locator('.al-segment span').all_text_contents())==source
    q.locator('[data-al="play"]').click();assert q.evaluate('window.__utterances.length')==1;q.locator('[data-al="play"]').click();assert q.locator('#al-status').inner_text()=='En pausa.';q.locator('[data-al="play"]').click();q.evaluate('window.__lastUtterance.onend()');assert q.locator('#al-position').input_value()=='1';q.locator('[data-al="save"]').click();assert q.evaluate('window.__test.getState().audioLearning[0].position')==1
    q.locator('[data-al="close"]').click();q.locator('#al-root').wait_for(state='hidden');q.locator('[data-action="audio-learning"]').click();q.locator('[data-al="open"]').click();assert q.locator('#al-position').input_value()=='1'
    q.locator('[data-al="mode"][data-id="solo"]').click();q.locator('[data-al="prepare"]').click();q.get_by_text('Una voz.',exact=True).wait_for();q.locator('[data-al="mode"][data-id="duo"]').click();q.locator('[data-al="prepare"]').click();q.get_by_text('Segunda voz.',exact=True).wait_for();q.locator('[data-al="play"]').click();q.evaluate('window.__lastUtterance.onend()');assert q.evaluate('window.__utterances.slice(-2).map(x=>x[1])')==['a','b'];q.locator('[data-al="stop"]').click();q.locator('[data-al="save"]').click();assert q.evaluate('window.__test.getState().audioLearning.length')==2
    q.locator('.al-export summary').click();q.locator('[data-al="library"]').click();q.get_by_text('Audio guardado.',exact=True).wait_for();assert q.evaluate('window.__test.getState().audio.at(-1).noteIds[0]')=='al-test';q.locator('.al-export summary').click()
    q.evaluate("document.querySelector('#modal').scrollTop=0");q.screenshot(path='/tmp/k214-audio-regression.png');q.locator('[data-al="close"]').click();q.locator('#al-root').wait_for(state='hidden');assert q.locator('#editor').inner_text()==source
    q.evaluate('window.__test.go("audio")');q.locator('[data-action="audio-learning"]').click();assert q.locator('.al-episode').count()==2;q.locator('[data-al="open"]').first.click();assert q.locator('#al-position').input_value()=='1';assert not errors,errors
    print('PASS: literal source, segment tracking, pause/resume, saved position, single and duo script, two voices, WAV library linkage, reopening. Mocked speech, Ollama, WAV response and storage.')
    b.close()
