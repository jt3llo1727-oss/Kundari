"""Isolated browser DOM tests. Uses production JS/CSS, in-memory storage instead of IndexedDB.
Does not verify service-worker caching, native Safari or real storage."""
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
    code+='\nmodules.storage={load:async()=>null,save:async v=>{window.__snapshot=structuredClone(v)},putBlob:async()=>{},getBlob:async()=>null,delBlob:async()=>{},replaceAll:async()=>{}};'
    app=(root/'app.js').read_text();app=re.sub(r"import\s*\{([^}]+)\}\s*from\s*'\./([^']+)\.js';",lambda m:'const {'+m[1]+'}=modules['+json.dumps(m[2])+'];',app)
    # about:blank has no service worker access; do not invoke registration in this harness.
    app=app.replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
    app+='\n'+(root.parent/'tests'/'demo-fixture.js').read_text().replace('if(state.notes.length||state.folders.length){toast(\'El ejemplo solo se carga en un espacio vacío.\');return;}','state.notes=[];state.folders=[];state.profile.pet=\'Hurón\';state.profile.marketExamples=true;')+'\nwindow.__loadFixture=loadDemo;'
    code+='\n'+app+'\nwindow.__test={getState:()=>state,go,openNote,measurePages,buildDocx,pageLayout,getNote:note,commitEditor};'
    q.evaluate('(async()=>{'+code+'})()')
    q.locator('[data-action="onboard-finish"]').click();q.evaluate('window.__loadFixture()');q.locator('[data-action="open-note"]').first.click()
    ed=q.locator('#editor');original=ed.inner_html()
    q.locator('.editor-tabs [data-action="draw"]').click()
    board=q.locator('#ki-board');board.wait_for()
    def pt(x,y):
        r=board.bounding_box();return (r['x']+x*r['width']/1200,r['y']+y*r['height']/850)
    def trace(points):
        q.mouse.move(*pt(*points[0]));q.mouse.down()
        for p in points[1:]:q.mouse.move(*pt(*p),steps=4)
        q.mouse.up()
    def tool(name):q.locator('[data-ink="tool"][data-tool="'+name+'"]').click()
    def count():return q.evaluate('window.__test.getNote().ink.strokes.length')
    q.locator('#ki-paper').select_option('grid')
    trace([(110,100),(420,100)]);assert count()==1
    tool('eraser');trace([(250,100),(250,102)]);assert count()==2
    q.locator('[data-ink="undo"]').click();assert count()==1
    q.locator('[data-ink="redo"]').click();assert count()==2
    q.locator('[data-ink="undo"]').click();tool('lasso');trace([(80,70),(450,70),(450,140),(80,140),(80,70)]);assert '1 seleccionados' in q.locator('#ki-status').inner_text()
    old=q.evaluate('window.__test.getNote().ink.strokes[0].points[0].x');trace([(180,100),(220,160)]);assert q.evaluate('window.__test.getNote().ink.strokes[0].points[0].x')>old+25
    q.locator('[data-ink="larger"]').click();assert q.evaluate('window.__test.getNote().ink.strokes[0].width')>4
    q.locator('[data-ink="duplicate"]').click();assert count()==2
    q.locator('[data-ink="delete"]').click();assert count()==1
    tool('marker');trace([(130,240),(500,240)]);tool('rect');trace([(620,110),(1000,270)]);tool('ellipse');trace([(650,390),(900,610)]);tool('arrow');trace([(380,270),(620,440)]);tool('fountain');trace([(110,420),(190,390),(250,450),(380,410)]);assert count()==6
    tool('eraser');q.locator('#ki-erase').select_option('whole');trace([(770,390),(780,390)]);assert count()==5
    q.locator('[data-ink="undo"]').click();assert count()==6
    q.locator('[data-ink="close"]').click();assert ed.inner_html()==original
    q.locator('.editor-tabs [data-action="draw"]').click();assert count()==6;assert q.locator('#ki-paper').input_value()=='grid'
    q.screenshot(path='/tmp/kundari-015-legacy-ink.png')
    q.locator('[data-ki-page="add"]').click();assert q.locator('#ki-page-select').input_value()=='1'
    q.locator('#ki-paper').select_option('lined');q.locator('#ki-snap').check();trace([(100,150),(200,150),(400,150)]);assert q.evaluate('window.__test.getNote().ink.pages[0].strokes[0].tool')=='line'
    tool('marker');trace([(120,250),(390,250)]);assert q.evaluate('window.__test.getNote().ink.pages[0].strokes.length')==2
    q.locator('[data-ki-page="duplicate"]').click();assert q.evaluate('window.__test.getNote().ink.pages.length')==2
    q.locator('[data-ki-page="left"]').click();assert q.locator('#ki-page-select').input_value()=='1'
    q.on('dialog',lambda d:d.accept());q.locator('[data-ki-page="delete"]').click();assert q.evaluate('window.__test.getNote().ink.pages.length')==1
    q.locator('[data-ki-page="prev"]').click();assert count()==6
    q.locator('[data-ki-page="next"]').click();q.locator('[data-ink="close"]').click();q.locator('.editor-tabs [data-action="draw"]').click();assert q.locator('#ki-page-select').input_value()=='1';assert q.locator('#ki-paper').input_value()=='lined'
    q.screenshot(path='/mnt/data/Kundari-v0.15-vista.png')
    q.locator('[data-ki-page="prev"]').click();assert count()==6
    assert not errors,errors
    print('PASS: notebook migration, drawing, shape assist, page add/duplicate/reorder/delete, reopen and old first sheet preserved.')
    b.close()
