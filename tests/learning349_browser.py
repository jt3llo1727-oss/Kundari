"""Isolated Chromium using the production study module and a synthetic local fixture."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import re,json,sys
root=Path(__file__).resolve().parents[1]/'public'
mods=['study-model','research51','learning349','study-center']
def bundle(n):
    src=(root/(n+'.js')).read_text()
    src=re.sub(r"import\s*\{([^}]+)\}\s*from\s*'\./([^']+)\.js';",lambda m:'const {'+m[1]+'}=modules['+json.dumps(m[2])+'];',src)
    names=[]
    def exp(m):
        names.append(m[2]);return m[1]+' '+m[2]
    src=re.sub(r'export\s+(const|function|async function|let|class)\s+(\w+)',exp,src)
    return src+'\nreturn {'+','.join(names)+'};'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);q=b.new_page(viewport={'width':1100,'height':820},accept_downloads=True);q.set_default_timeout(4000)
    errors=[];q.on('pageerror',lambda e:errors.append(str(e)))
    q.set_content('<style>'+ (root/'styles.css').read_text()+'</style><main id="study-center" style="max-width:1050px;margin:auto;padding:20px"></main>')
    code='const modules={};\n'+'\n'.join('modules['+json.dumps(n)+']=(()=>{'+bundle(n)+'})();' for n in mods)
    code+='''\nwindow.state={profile:{},folders:[{name:'Cardiología'},{name:'Neurología'}],notes:[],files:[],cards:[{id:'a',front:'¿Qué es la precarga?',back:'Estiramiento previo',subject:'Cardiología',due:0},{id:'b',front:'Pregunta de neuro',back:'Respuesta',subject:'Neurología',due:0}],studyData:{goal:10,reviews:[],questions:[{id:'q',kind:'choice',subject:'Neurología',prompt:'Pregunta de ejemplo',options:['A','B'],correct:0,answer:'A'}],attempts:[{total:1,correct:0,rows:[{id:'q',correct:false}]}]}};modules['study-center'].mountStudy(document.querySelector('#study-center'),{state:window.state,persist:async()=>{},uid:()=>String(Math.random()),toast:m=>{throw Error(m)}});'''
    q.evaluate('()=>{'+code+'}')
    assert q.locator('.k349-plan').is_visible()
    if len(sys.argv)>1:q.screenshot(path=sys.argv[1])
    with q.expect_download() as d:q.locator('[data-sc="private-progress"]').click()
    out=json.loads(Path(d.value.path()).read_text());assert out['dueCards']==2 and out['pendingErrors']==1;assert 'Cardiología' not in json.dumps(out)
    q.locator('[data-sc="plan-cards"][data-key="Cardiología"]').click();assert 'precarga' in q.locator('.sc-flash').inner_text()
    q.locator('[data-sc="tab"][data-key="overview"]').click();q.locator('[data-sc="plan-errors"][data-key="Neurología"]').click();assert q.evaluate('state.studyData.session.questions[0].id')=='q'
    assert not errors,errors;b.close();print('PASS: plan, filtered review, exam with actual errors, aggregate download; isolated Chromium')
