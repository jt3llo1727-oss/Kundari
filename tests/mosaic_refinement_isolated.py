"""First Experience UI with mock storage; actual UI modules."""
from pathlib import Path
import re, json, base64, io, zipfile, xml.etree.ElementTree as ET
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'public'
modules=['subject-studio','kiremi-widget','kairumi-experience','connect-model','connect','first-experience','audio-learning-model','audio-learning','learning-model','learning','market-model','market','academic-model','workspace27','academic','personalization','study-model','study-center','audio-model','audio-studio','ink-model','ink-studio','craft-tools','free-canvas','word-tools','billing','library-model','library','creative','fonts','reliability','model','editor-tools','docx-export','document-exchange','print-preview','ferret-rig','animal-rigs','ferret-sprites','chameleon-sprites','raccoon-sprites','cerberus-sprites','pet-motion','kairumi-model','kairumi','kairumi-intent','interactive-blocks','kairumi-core','kairumi-personal']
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
    for path,mime in [('assets/books.svg','image/svg+xml'),('assets/logo-referencia.png','image/png'),('assets/kundari-mark.svg','image/svg+xml'),('assets/icon.svg','image/svg+xml'),('assets/icon-192.png','image/png'),('assets/kairumi-sun.svg','image/svg+xml')]:
        app=app.replace(path,'data:'+mime+';base64,'+base64.b64encode((root/path).read_bytes()).decode())
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,commitEditor,action,sanitize,k216InsertBlock,k216Toggle};'
    q.evaluate("""saved=>{window.__snapshot=saved;window.__requests=[];window.fetch=async(url,opts)=>{if(url.endsWith('/status'))return new Response(JSON.stringify({configured:true,model:'modelo-prueba',visionConfigured:true,webConfigured:true}));const body=JSON.parse(opts.body);window.__requests.push(body);return new Response(JSON.stringify({text:'Texto revisado',sources:body.webQuery?[{url:'https://example.org/',title:'Fuente de prueba'}]:undefined,truncated:false,review:{status:'revised',issues:['Se conservó la frase']}}));};window.__local=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>window.__local.get(k)??null,setItem:(k,v)=>window.__local.set(k,v),removeItem:k=>window.__local.delete(k)}})}""",saved)
    q.evaluate('(async()=>{'+code+'})()')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);q=b.new_page(viewport={'width':1440,'height':1000});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));setup(q)
    q.locator('[data-action=identity-local]').click();q.locator('[data-action=onboard-finish]').click();q.locator('.hw-home').wait_for()
    q.evaluate("""()=>{const s=window.__test.getState();s.folders=[{id:'card',name:'Cardiología',color:'#963c49'}];const titles=['Electrocardiografía','Arritmias','Bloqueos cardíacos','Insuficiencia cardíaca','Hipertensión','Valvulopatías','Síndrome coronario','Cardiopatías'];const colors=['#8b3043','#7e729e','#a66e45','#486d64','#577ba2','#a66e86','#7a5346','#777f61'];s.notes=titles.map((title,i)=>({id:'n'+i,title,folder:'card',html:'<h2>'+title+'</h2><p>Apuntes de ejemplo para la prueba visual.</p>',updated:Date.now()-i*1000,mode:'continuous',bookCover:{color:colors[i],spine:colors[i],pattern:'plain',symbol:'heart'}}));s.profile.flexWorkspace={'folder:card':{mode:'grid',size:'normal',cardHeights:Object.fromEntries(titles.map((_,i)=>['note:n'+i,['tall','short','medium','short','tall','medium','short','medium'][i]]))}};window.__test.go('home')}""")
    q.locator('.ks-subject-item [data-action=open-subject]').first.click();q.locator('.kn-shelf-cover').first.wait_for();assert q.locator('.kn-shelf-cover').count()==8
    def view(mode):
        q.locator('.kw-view-menu summary').first.click();q.locator(f'.kw-view-menu [data-id={mode}]').first.click();q.wait_for_timeout(200)
    def geometry():
        return q.locator('#note-results .k2810-note-grid').first.evaluate("""g=>[...g.children].map(e=>{let r=e.getBoundingClientRect(),c=e.querySelector('.k16-book').getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height,cw:c.width,ch:c.height}})""")
    a=geometry();assert len(set(round(x['ch']) for x in a))==1,a
    q.mouse.move(100,40);q.wait_for_timeout(180);q.screenshot(path='/mnt/data/Kundari-Ordenado.png',full_page=True)
    view('mosaic');a=geometry();print('Mosaic',a);assert len(set(round(x['ch']) for x in a))>=3,a;assert len(set(round(x['cw']) for x in a))==1,a
    for i,x in enumerate(a):
        for y in a[i+1:]:
            assert min(x['x']+x['w'],y['x']+y['w'])<=max(x['x'],y['x'])+1 or min(x['y']+x['h'],y['y']+y['h'])<=max(x['y'],y['y'])+1,(x,y)
    q.mouse.move(100,40);q.wait_for_timeout(180);q.screenshot(path='/mnt/data/Kundari-Mosaico-Craft.png',full_page=True)
    q.set_viewport_size({'width':760,'height':950});q.wait_for_timeout(300);a=geometry();assert all(x['x']+x['w']<=760+1 for x in a),a
    q.set_viewport_size({'width':1440,'height':1000});q.wait_for_timeout(300);q.locator('[data-flex-note=n0]').hover();q.locator('[data-flex-note=n0] [data-action=kh-note-height]').click();q.locator('[name=height]').select_option('short');q.locator('#dialog-form [type=submit]').click();q.wait_for_timeout(200);assert q.locator('[data-flex-note=n0]').evaluate("e=>e.classList.contains('kh-height-short')")
    view('cards');a=geometry();assert len(set(round(x['ch']) for x in a))==1,a;assert not errors,errors
    print('PASS grid equal covers, masonry three heights equal widths, no overlap, resize, height change, gallery uniform. Mock storage.');b.close()
