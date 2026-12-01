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
    q.locator('[data-action="onboard-finish"]').click();q.locator('.k16-book-item').wait_for()
    q.evaluate("""()=>{const s=window.__test.getState();s.folders.push({id:'card',name:'Cardiología',color:'#963c49',bookCover:{color:'#963c49',spine:'#652631',symbol:'line-pulse',pattern:'plain'}});window.__test.go('notes')}""")
    q.locator('.k27-book-link[data-id=card]').click();q.evaluate("window.__test.action('new-note')");q.locator('#editor').wait_for();q.locator('#note-title').fill('Fisiología cardíaca');q.locator('#editor').fill('Texto de prueba');q.evaluate('window.__test.commitEditor()')
    assert q.locator('.k281-compact').is_visible() and q.locator('.k281-full-tools').is_hidden();assert q.locator('.k282-current-book').is_visible();assert q.locator('.k282-global-menu').is_visible() and q.locator('.k282-global-menu .nav').is_hidden();q.locator('.k282-global-menu summary').first.click();assert q.locator('.k282-global-menu .nav').is_visible();q.locator('.k282-global-menu summary').first.click();assert q.locator('.k282-insert-strip').is_visible();assert q.locator('[data-k282-action=paragraph]').is_visible()
    q.evaluate("""()=>{const ed=document.querySelector('#editor');const r=document.createRange();r.selectNodeContents(ed);getSelection().removeAllRanges();getSelection().addRange(r)}""")
    q.locator('[data-k281-cmd=bold]').click();assert '<b>Texto de prueba</b>' in q.evaluate('window.__test.getState().notes.at(-1).html')
    q.evaluate("""()=>{const ed=document.querySelector('#editor');const r=document.createRange();r.selectNodeContents(ed);getSelection().removeAllRanges();getSelection().addRange(r)}""");q.locator('[data-k281-proxy=font-size]').select_option('4');assert 'size="4"' in q.evaluate('window.__test.getState().notes.at(-1).html') or 'font-size' in q.evaluate('window.__test.getState().notes.at(-1).html')
    q.locator('[data-k281-action=accent][data-k281-value="#91b38d"]').click();assert q.evaluate('window.__test.getState().notes.at(-1).appearance.accent')=='#91b38d'
    q.locator('[data-k281-action=k16-page]').click();q.locator('#dialog-form [name=title]').fill('Ciclo cardíaco');q.locator('#dialog-form [name=body]').fill('Texto de la subpágina');q.locator('#dialog-form button[type=submit]').click();q.locator('#editor .k16-page-card').wait_for();parent=q.evaluate("window.__test.getState().notes.find(n=>n.title==='Fisiología cardíaca').id");child=q.evaluate("window.__test.getState().notes.find(n=>n.title==='Ciclo cardíaco')");assert child['parentId']==parent
    q.locator('[data-k281-action=more]').click();assert q.locator('.tool-categories').is_visible();q.locator('[data-action=tools-group][data-id="2"]').click();assert q.locator('.ribbon [data-action=k16-page]').is_visible()
    q.locator('[data-k281-action=more]').click();assert q.locator('.k281-full-tools').is_hidden()
    q.locator('[data-k281-action=pro-vertical]').click();q.locator('#editor.k215-vertical-editor').wait_for();assert 'Texto de prueba' in q.locator('#editor').inner_text()
    q.locator('[data-k281-action=paper-mode]').click();q.locator('#editor.paged').wait_for();assert 'Texto de prueba' in q.locator('#editor').inner_text()
    q.locator('[data-k281-action=editor-text]').click();assert 'Texto de prueba' in q.locator('#editor').inner_text();assert q.locator('.k27-shelf [data-action=open-note][data-id="'+child['id']+'"]').is_visible()
    q.locator('.k27-shelf [data-action=open-note][data-id="'+child['id']+'"]').click();assert 'Texto de la subpágina' in q.locator('#editor').inner_text();q.locator('.k26-crumb [data-action=open-note]').click();assert 'Texto de prueba' in q.locator('#editor').inner_text()
    q.locator('.k281-workspace-options summary').click();q.locator('[data-action=tools-side]').click();assert q.locator('.k281-full-tools').is_visible() and q.locator('.k281-compact').is_hidden();q.locator('[data-action=tools-top]').click();q.locator('.k281-workspace-options summary').click()
    q.locator('[data-k281-action=accent][data-k281-value="#5a0f14"]').click();q.locator('[data-k282-action=insert-table]').click();assert q.locator('#dialog-form').is_visible();q.evaluate("document.querySelector('#modal').close()")
    q.evaluate("""()=>{document.querySelector('#editor').innerHTML='<h1>Fisiología cardíaca</h1><p><small>CARDIOLOGÍA · FISIOLOGÍA</small></p><div class="k16-card k16-tone-rose"><h3>Idea clave</h3><p>El corazón funciona como una bomba que impulsa la sangre a través de la circulación.</p></div><h2>El corazón</h2><p>La actividad cardíaca se coordina mediante el sistema de conducción.</p><div class="k16-cols k16-cols-2"><div class="k16-col"><div class="k16-card k16-tone-rose"><h3>Ciclo cardíaco</h3><p>Sístole: contracción. Diástole: relajación y llenado.</p></div></div><div class="k16-col"><div class="k16-card k16-tone-gold"><h3>Gasto cardíaco</h3><p><b>GC = FC × VS</b></p></div></div></div><h2>Comparación</h2><table><tbody><tr><th>Característica</th><th>Sístole</th><th>Diástole</th></tr><tr><td>Actividad ventricular</td><td>Contracción</td><td>Relajación</td></tr></tbody></table>';window.__test.commitEditor()}""")
    q.evaluate('window.__test.commitEditor()');q.locator('[data-k281-action=k283-gallery]').click();assert q.locator('.k283-grid').count()==3;q.screenshot(path='/mnt/data/Kundari-v0.28.5-galeria.png');q.locator('[data-action=k283-paper][data-id=grid]').click();assert q.evaluate('window.__test.getState().notes.find(n=>n.id===\"'+parent+'\").appearance.paper')=='grid';q.locator('[data-k281-action=k283-gallery]').click();q.locator('[data-action=k283-paper][data-id=white]').click();q.locator('[data-k281-action=k283-gallery]').click();q.locator('[data-k285-tab=columns]').click();q.locator('[data-action=k283-columns][data-id="70"]').click();assert q.locator('#editor .k16-cols-70').count()==1;assert 'Fisiología cardíaca' in q.locator('#editor').inner_text();q.evaluate("document.querySelector('#editor .k16-cols-70').remove();window.__test.commitEditor()")
    # Visual controls: tabs, accessible navigation, and actual dock placement.
    q.locator('[data-k281-action=k283-gallery]').click();assert q.locator('[role=tab]').count()==5
    for key in ['templates','columns','styles','elements','paper']:
        q.locator('[data-k285-tab='+key+']').click();assert q.locator('#k285-panel-'+key).is_visible();assert q.locator('.k285-gallery-panel:visible').count()==1
    q.locator('[data-k285-tab=paper]').press('ArrowRight');assert q.locator('#k285-panel-templates').is_visible();q.screenshot(path='/mnt/data/Kundari-v0.28.5-diseno.png');q.locator('[data-action=close]').click()
    q.locator('.k281-document-options summary').click();q.locator('.k285-document-body [data-action=export-note]').click();assert q.locator('.k285-export [data-action=export-docx]').is_visible();q.screenshot(path='/mnt/data/Kundari-v0.28.5-exportacion.png');q.locator('[data-action=close]').click();q.locator('.k281-document-options summary').click()
    before=q.locator('#editor').inner_html();q.locator('.k281-workspace-options summary').click()
    for a,place in [('tools-left','left'),('tools-side','side'),('tools-bottom','bottom'),('tools-hide','hidden'),('tools-top','top')]:
        q.locator('[data-action='+a+']').click();assert q.locator('.writing-workspace').get_attribute('data-tool-placement')==place;assert q.locator('[data-action='+a+']').get_attribute('aria-pressed')=='true';assert q.locator('#editor').inner_html()==before
        if place=='hidden':assert q.locator('.tool-dock').is_hidden()
        else:
            d=q.locator('.tool-dock').bounding_box();e=q.locator('.writing-document').bounding_box();assert (d['x']<e['x'] if place=='left' else d['x']>e['x'] if place=='side' else d['y']>e['y'] if place=='bottom' else d['y']<e['y']),(place,d,e)
    q.screenshot(path='/mnt/data/Kundari-v0.28.5-ubicacion.png');q.locator('.k281-workspace-options summary').click()
    assert q.locator('.k285-space [data-id=home]').is_visible();assert q.evaluate("document.querySelector('.k285-space').compareDocumentPosition(document.querySelector('.k27-shelf')) & Node.DOCUMENT_POSITION_FOLLOWING")
    # The format, insert and document edges must agree, not just fit their contents.
    for w in [1440,1280,1024,768]:
        q.set_viewport_size({'width':w,'height':1000});q.wait_for_timeout(80)
        result=q.evaluate("""()=>{const r=document.querySelector('.k281-ribbon'),a=document.querySelector('.k284-actionbar'),d=document.querySelector('#editor');const rr=r.getBoundingClientRect(),ar=a.getBoundingClientRect(),dr=d.getBoundingClientRect();return {edges:[rr.left,rr.right,ar.left,ar.right,dr.left,dr.right],overflows:[r,a].map(el=>el.scrollWidth-el.clientWidth),groups:[...r.querySelectorAll('.k281-group')].map(g=>g.scrollWidth-g.clientWidth)}}""")
        print(w,result,flush=True)
        assert abs(result['edges'][0]-result['edges'][4])<=2 and abs(result['edges'][1]-result['edges'][5])<=2 and abs(result['edges'][2]-result['edges'][4])<=2 and abs(result['edges'][3]-result['edges'][5])<=2,result
        assert max(result['overflows']+result['groups'])<=2,result
    q.set_viewport_size({'width':1440,'height':1000});q.wait_for_timeout(80)
    q.screenshot(path='/mnt/data/Kundari-v0.28.5-editor.png');q.set_viewport_size({'width':390,'height':844});assert q.locator('#editor').is_visible();assert q.locator('.k281-compact').is_visible();q.screenshot(path='/mnt/data/Kundari-v0.28.5-movil.png');q.set_viewport_size({'width':1440,'height':1000});q.locator('.k285-space [data-id=home]').click();q.locator('.k27-book-link[data-id=card]').click();assert q.locator('.k285-space [data-id=home]').is_visible();q.evaluate("()=>{const s=window.__test.getState();for(let i=0;i<40;i++)s.folders.push({id:'testbook'+i,name:'Cuaderno de prueba '+i,color:'#803741'});window.__test.go('notes')}");q.locator('.sidebar').evaluate("e=>e.scrollTop=e.scrollHeight");q.wait_for_timeout(80);assert q.locator('.k285-space [data-id=home]').bounding_box()['y']>=0;assert q.locator('.k285-space [data-id=home]').bounding_box()['y']<100;q.locator('.k285-space [data-id=home]').click();assert q.locator('.k285-space [data-id=home]').get_attribute('class')=='active';assert not errors,errors
    print('PASS: barra compacta, negrita, acento persistido, subpáginas, árbol lateral, herramientas anteriores, vistas y modo lateral. Chromium con almacenamiento simulado.');b.close()
