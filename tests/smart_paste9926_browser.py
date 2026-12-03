from playwright.sync_api import sync_playwright
from pathlib import Path
import re,base64,json
assets={}
root=Path(__file__).resolve().parents[1]/'public'
output=Path('/mnt/data');output.mkdir(exist_ok=True)
sources={p.name:p.read_text() for p in root.glob('*.js') if p.name!='sw.js'}
sources['storage.js']='export const load=async()=>window.__saved,save=async x=>{window.__saved=structuredClone(x)},putBlob=async(id,b)=>{(window.__blobs??=new Map()).set(id,b)},getBlob=async id=>window.__blobs?.get(id)||null,delBlob=async id=>window.__blobs?.delete(id),replaceAll=save,saveWithDeletedBlobs=async(x,ids)=>{if(window.__failDelete)throw Error("Fallo simulado");window.__saved=structuredClone(x);for(const id of ids)window.__blobs?.delete(id)};'
# inline app logo and pet assets referenced directly, preserve source behavior otherwise
for file in ['assets/icon-192.png','assets/icon.svg','assets/logo-referencia.png','assets/kairumi-sun.svg','assets/kundari-mark.svg']:
 data='data:'+('image/svg+xml' if file.endswith('.svg') else 'image/png')+';base64,'+base64.b64encode((root/file).read_bytes()).decode()
 sources['app.js']=sources['app.js'].replace(file,data)
sources['app.js']=sources['app.js'].replace('const view=sessionView574(info,currentScope569());if(view===','const view=window.__accountMock&&!window.__founderMock?\'match\':sessionView574(info,currentScope569());if(view===')
sources['app.js']+='\nwindow.__newNote=newNote;window.__sanitize26=sanitize;window.__prepare26=prepareRich;window.__import26=richImport9926;window.__block26=blockHtml;window.__commit26=commitEditor;window.__openNote=openNote;window.__titleStyle=titleStyle540;window.__setAppearance23=(mode)=>{state.profile.appearanceMode530=mode;applyCustomTheme()};window.__folderDialog=folderDialog;window.__notebookCoverDialog=notebookCoverDialog;window.__notebookCreate=notebookCreate;window.__openNotebook=openNotebook;window.__bookCover=bookCover;window.__subjectTile=subjectTile;window.__go=go;window.__act=action;window.__state=()=>state;window.__render=render;window.__persist=persist;window.__form=formDialog;window.__health=healthDialog;window.__account=accountDialog;window.__ownerSetup=founderSetup997;window.__premium= premiumDialog999;window.__setFree=()=>{const email="demo@example.test";setScope569(accountScope569({email}));sessionInfo574={account:{email},access:{role:"free",active:false}};};window.__setFounder=()=>{const email="demo@example.test";setScope569(accountScope569({email}));sessionInfo574={account:{email},role:"founder",founderEligible:true,accountLabel:"kundari.ceo",passwordAccount:true};};'
sources['app.js']=sources['app.js'].replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(e=>console.warn('Modo offline:',e));",'')
assets={str(f.relative_to(root)):'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/mascotas').glob('polish-*.png'))+list((root/'assets/mascotas').glob('identity370-*.png'))+[root/'assets/mascotas/cerbero-marcha.png',root/'assets/mascotas/camaleon-marcha.png']}
welcome={f.name:base64.b64encode(f.read_bytes()).decode() for f in list((root/'assets/welcome362').iterdir())+list((root/'assets/class510').iterdir())}
# Create actual ESM modules in dependency order using blob URLs. No server/navigation needed.
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process']);page=b.new_page(viewport={'width':1440,'height':900});page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content('<link rel="icon" href="data:,"/><style>'+ (root/'styles.css').read_text().replace('assets/kundari-official-mask544.png','data:image/png;base64,'+base64.b64encode((root/'assets/kundari-official-mask544.png').read_bytes()).decode()).replace('assets/composition-seamless.png','data:image/png;base64,'+base64.b64encode((root/'assets/composition-seamless.png').read_bytes()).decode())+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>');page.evaluate('''async ({sources,assets,welcome})=>{const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){prop.set.call(this,assets[v]||v)}});const map=new Map();window.__saved=undefined;const ls=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>ls.get(k)??null,setItem:(k,v)=>ls.set(k,v),removeItem:k=>ls.delete(k)}});new MutationObserver(()=>{for(const i of document.images){const a=i.getAttribute('src');if(assets[a])i.src=assets[a];}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});window.fetch=async (u,opts)=>{if(window.__accountMock&&String(u).includes('/api/account/')){let d={};if(String(u).endsWith('/status'))d={account:{email:'demo@example.test'},mode:'local',providers:{},...(window.__founderMock?{role:'founder',founderEligible:true,accountLabel:'kundari.ceo',passwordAccount:true,financeAdmin950:true}:{})};else if(String(u).endsWith('/snapshot/meta'))d={revision:null,updated:null};else if(String(u).endsWith('/snapshot/history'))d={revisions:[]};return Response.json(d)}if(String(u).includes('/api/region910/rates'))return Response.json({source:'ECB',date:new Date().toISOString().slice(0,10),rates:{EUR:1,MXN:20,USD:1.1}});if(String(u).includes('/api/kairumi/generate'))return new Response(JSON.stringify({text:'Revisión simulada: compara las cavidades con el fragmento.'}));const a=welcome[String(u).split('/').pop()];return a?new Response(Uint8Array.from(atob(a),c=>c.charCodeAt(0))):new Response('{}',{status:404})};function url(n){if(map.has(n))return map.get(n);let s=sources[n];if(!s)throw Error(n);s=s.replace(/(from\\s*['"]|import\\s*['"])(\\.\\/[^'"]+)(['"])/g,(_,a,b,c)=>a+url(b.slice(2))+c);const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));map.set(n,u);return u;}await import(url('app.js'));}''',{'sources':sources,'assets':assets,'welcome':welcome})

 page.wait_for_selector('#k900-first form',timeout=8000);page.locator('#k900-first button').click();page.wait_for_selector('.ki-entry-card');page.locator('[data-action=identity-local]').click();page.locator('[data-action=onboard-finish]').click();page.wait_for_selector('.k538-tour');page.locator('[data-tour=done]').click();page.locator('[data-tour=pause]').click()
 page.evaluate("window.__accountMock=true;__setFree();__newNote()")
 # 0.99.27: exercise actual keyboard shortcuts, ribbon buttons and document isolation.
 page.locator('#note-title').fill('Historial prueba')
 page.locator('#editor').click()
 page.keyboard.insert_text('Primera edición')
 assert 'Primera edición' in page.locator('#editor').inner_text()
 page.keyboard.press('Meta+z')
 assert 'Primera edición' not in page.locator('#editor').inner_text()
 page.keyboard.press('Meta+Shift+z')
 assert 'Primera edición' in page.locator('#editor').inner_text()
 # Use real commands in compact toolbar: k281 button or value-based binding.
 undo=page.locator('.k281-compact :is([data-k281-cmd=undo],[data-k281-value=undo])').first
 redo=page.locator('.k281-compact :is([data-k281-cmd=redo],[data-k281-value=redo])').first
 undo.click(); assert 'Primera edición' not in page.locator('#editor').inner_text()
 redo.click(); assert 'Primera edición' in page.locator('#editor').inner_text()
 page.locator('#note-title').fill('Título cambiado');page.keyboard.press('Control+z');assert page.locator('#note-title').input_value()=='Historial prueba'
 page.keyboard.press('Control+y');assert page.locator('#note-title').input_value()=='Título cambiado'
 print('PASS: real document undo/redo keyboard, ribbon and title')
 # New note and default direct paste, no chooser.
 page.evaluate('__newNote()')
 page.locator('#editor').click()
 page.evaluate('''()=>{const ed=document.querySelector('#editor'),r=document.createRange();r.selectNodeContents(ed.querySelector('.k215-sheet')||ed);r.collapse(true);getSelection().removeAllRanges();getSelection().addRange(r);const c=new DataTransfer();c.setData('text/html','<style>.cols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.card{background:#fde7e7;border-left:8px solid #a52532;border-radius:8px;padding:14px}tr:nth-child(even){background:#fff5e8}</style><div class="cols"><div class="card">Tarjeta A</div><div class="card">Tarjeta B</div></div><table><tbody><tr><td>Uno</td></tr><tr><td>Dos</td></tr></tbody></table>');ed.dispatchEvent(new ClipboardEvent('paste',{clipboardData:c,bubbles:true,cancelable:true}));}''')
 page.wait_for_selector('#editor .k9927-rich')
 assert page.locator('#editor .k9927-rich [style*="grid-template-columns"]').count()==1
 assert page.locator('#editor .k9927-rich [style*="border-left-width:8px"]').count()==2
 assert page.locator('#editor tr').nth(1).evaluate('e=>getComputedStyle(e).backgroundColor')=='rgb(255, 245, 232)'
 n=page.evaluate('__state().notes.find(n=>n.html.includes("Tarjeta A"))');assert n
 page.keyboard.press('Meta+z');assert 'Tarjeta A' not in page.locator('#editor').inner_text()
 page.keyboard.press('Meta+Shift+z');assert 'Tarjeta A' in page.locator('#editor').inner_text()
 page.evaluate('__openNote('+json.dumps(n['id'])+')');assert page.locator('#editor .k9927-rich [style*="grid-template-columns"]').count()==1
 print('PASS: direct rich paste, cards, grid, nth-child, undo/redo and reopen')
 page.evaluate('__newNote();__state().profile.paste9926="ask"')
 page.locator('#note-title').fill('Estado de choque')
 # Use actual visible ribbon to test reversible formatting and reset.
 title=page.locator('#note-title');title.click()
 for cmd,style in [('bold','fontWeight'),('italic','fontStyle'),('underline','textDecorationLine')]:
  button=page.locator(f'.k281-compact [data-k281-cmd={cmd}]');before=title.evaluate(f'e=>getComputedStyle(e).{style}');button.click();after=title.evaluate(f'e=>getComputedStyle(e).{style}');assert after!=before,(cmd,before,after);button.click();assert title.evaluate(f'e=>getComputedStyle(e).{style}')==before,cmd
 page.locator('.k281-compact [data-k281-cmd=italic]').click();page.locator('.k281-compact [data-k281-cmd=underline]').click();page.locator('.k281-compact [data-k281-cmd=removeFormat]').click();assert title.evaluate('e=>getComputedStyle(e).fontWeight')=='400';assert title.evaluate('e=>getComputedStyle(e).fontStyle')=='normal';assert title.evaluate('e=>getComputedStyle(e).textDecorationLine')=='none'
 page.locator('#editor').click()
 page.evaluate('''()=>{const ed=document.querySelector('#editor'),target=ed.querySelector('.k215-sheet')||ed;target.innerHTML='<p><b><i><u>Formato de prueba</u></i></b></p>';const r=document.createRange();r.selectNodeContents(target.querySelector('p'));getSelection().removeAllRanges();getSelection().addRange(r);}''')
 page.wait_for_timeout(100);page.locator('.k281-compact [data-k281-cmd=removeFormat]').click();assert page.locator('#editor b,#editor i,#editor u').count()==0
 # Clear a heading and toggle body styles while retaining the selected words.
 page.evaluate('''()=>{const ed=document.querySelector('#editor'),target=ed.querySelector('.k215-sheet')||ed;target.innerHTML='<h2 style="color:orange">Título del cuerpo</h2><p>Texto sin formato</p><table><tbody><tr><td>Celda</td></tr></tbody></table>';const r=document.createRange();r.selectNodeContents(target.querySelector('h2'));getSelection().removeAllRanges();getSelection().addRange(r);}''')
 page.wait_for_timeout(100);page.locator('.k281-compact [data-k281-cmd=removeFormat]').click();assert page.locator('#editor h2').count()==0;assert 'Título del cuerpo' in page.locator('#editor').inner_text();assert page.locator('#editor table').count()==1
 page.evaluate('''()=>{const ed=document.querySelector('#editor'),p=[...ed.querySelectorAll('p')].find(e=>e.textContent==='Texto sin formato');const r=document.createRange();r.selectNodeContents(p);getSelection().removeAllRanges();getSelection().addRange(r);}''')
 page.wait_for_timeout(100)
 for cmd in ['bold','italic','underline']:
  button=page.locator(f'.k281-compact [data-k281-cmd={cmd}]');button.click();assert page.evaluate('(cmd)=>document.queryCommandState(cmd)',cmd),cmd;button.click();assert not page.evaluate('(cmd)=>document.queryCommandState(cmd)',cmd),cmd
 print('PASS: clear heading without removing table, body styles reversible')
 page.evaluate('''()=>{const ed=document.querySelector('#editor'),target=ed.querySelector('.k215-sheet')||ed;target.innerHTML='<p><br></p>';const r=document.createRange();r.selectNodeContents(target.querySelector('p'));r.collapse(true);getSelection().removeAllRanges();getSelection().addRange(r);}''')
 print('PASS: title toggles twice and clear format in title and selected body')
 html = """<h2 style="color:#D97828">Estado de choque</h2><p style="background-color:#FFF5E8">Definición de prueba</p><table style="border-collapse:collapse"><thead><tr><th colspan="2" style="background-color:#F7D9BE">Tipos</th></tr></thead><tbody><tr><td>Hipovolémico</td><td>Distributivo</td></tr></tbody></table><svg xmlns="http://www.w3.org/2000/svg" width="120" height="80"><rect width="120" height="80" fill="#F7D9BE"/><path d="M60 65 L20 24 Q20 0 60 20 Q100 0 100 24 Z" fill="#A64F20"/><script>alert(1)</script></svg><img src="https://example.com/temporary.png" alt="Recurso de prueba"><span onclick="alert(1)">Texto</span><details><summary>Pregunta</summary><p>Respuesta</p></details><button onclick="alert(1)">Control externo</button>"""
 page.evaluate("""({html})=>{const c=new DataTransfer();c.setData('text/html',html);c.setData('text/plain','Estado de choque');document.querySelector('#editor').dispatchEvent(new ClipboardEvent('paste',{clipboardData:c,bubbles:true,cancelable:true}));}""",{'html':html})
 page.locator('[data-paste9926=original]').click()
 page.wait_for_selector('#editor .k9926-missing')
 assert page.locator('#editor table th').first.get_attribute('colspan')=='2'
 assert page.locator('#editor img').first.get_attribute('src').startswith('data:image/png;base64,')
 assert page.locator('#editor [onclick]').count()==0
 assert page.locator('#editor .k9926-static').count()==1
 page.locator('#editor').press('Control+End')
 page.evaluate(r"""()=>{const ed=document.querySelector('#editor'),r=document.createRange();r.selectNodeContents(ed);r.collapse(false);getSelection().removeAllRanges();getSelection().addRange(r);const c=new DataTransfer();c.setData('text/plain','| A | B |\n| --- | --- |\n| 1 | 2 |\n\n$$\\frac{a}{b}$$');ed.dispatchEvent(new ClipboardEvent('paste',{clipboardData:c,bubbles:true,cancelable:true}));}""")
 page.locator('[data-paste9926=original]').click()
 page.wait_for_selector('#editor .k9926-math math')
 assert page.locator('#editor mfrac').count()==1
 assert page.locator('#editor table').count()==2
 page.locator('#editor .k9926-math').first.dispatch_event('dblclick')
 page.locator('#dialog-form textarea').fill(r'\sqrt{x}')
 page.locator('#dialog-form button[type=submit]').click()
 page.wait_for_selector('#editor msqrt')
 page.evaluate('__commit26()')
 n=page.evaluate('__state().notes.find(n=>n.title==="Estado de choque")')
 assert n and 'data-k9926-math' in n['html'] and 'data:image/png;base64,' in n['html']
 page.evaluate('__openNote('+json.dumps(n['id'])+')')
 page.wait_for_selector('#editor msqrt')
 assert page.locator('#editor table').count()==2
 assert page.locator('#editor img').count()==1
 # Direct module validation with declared native interactive block and blocked resources.
 result=page.evaluate("""async()=>{const payload={version:1,type:'calculator',title:'Calculadora',inputs:[{id:'a',label:'A',min:0,max:10,step:1,value:2}],formula:'a*2',unit:''};const r=await __prepare26({html:__block26(payload)});return __sanitize26(r.html)}""")
 assert 'data-k-block' in result
 fixture=(root.parent/'examples'/'estado-de-choque-09926.html').read_text()
 page.evaluate("""async html=>{await __import26(new File([html],'Estado de choque - ejemplo.html',{type:'text/html'}));}""",fixture)
 page.wait_for_selector('#editor .k216-block')
 assert page.locator('#editor img').count()==4
 assert page.locator('#editor table').count()==1
 assert page.locator('#editor math').count()==2
 assert page.locator('#editor .k16-cols').count()==1
 assert page.locator('#editor .k216-block').locator('input').count()==2
 print('PASS: fixture import with four original SVG schematics, two formulae, table, native calculator and columns')
 page.screenshot(path=str(output/'Kundari-09927-pegado.png'))
 print('PASS: HTML table, SVG, missing image, dangerous handlers, Markdown table, MathML edit and reopen, native block data')
 # Optional real user fixture; not included in repository or version control.
 import os
 sample=os.environ.get('KUNDARI_TRIAGE_HTML')
 if sample:
  triage=Path(sample).read_text()
  page.evaluate("""async html=>{await __import26(new File([html],'Triage - prueba.html',{type:'text/html'}));}""",triage)
  assert page.locator('#editor h3').count()>=5
  assert page.locator('#editor h2').first.evaluate('e=>getComputedStyle(e).display')=='block'
  assert page.locator('#editor h2').first.evaluate('e=>getComputedStyle(e).backgroundColor')=='rgba(0, 0, 0, 0)'
  assert not page.locator('#editor .k9927-rich').first.inner_text().startswith('Triage y valoración primaria')
  assert page.locator('#editor [style*="border-left-width:8px"]').count()==5
  assert page.locator('#editor tbody tr').nth(1).evaluate('e=>getComputedStyle(e).backgroundColor')=='rgb(255, 245, 232)'
  page.screenshot(path=str(output/'Kundari-09927-triage-prueba.png'))
  print('PASS: user HTML triage five color cards, table row styling')
 # SVG data URLs (not just inline SVG) and original size/safe rendering.
 encoded=base64.b64encode(b'<svg xmlns="http://www.w3.org/2000/svg" width="90" height="110"><rect width="90" height="110" fill="#f7d9be"/><script>alert(1)</script></svg>').decode()
 r=page.evaluate("""async src=>__sanitize26((await __prepare26({html:'<img alt="SVG" style="width:65px" src="'+src+'">'})).html)""",'data:image/svg+xml;base64,'+encoded)
 assert 'data:image/png;base64,' in r and 'width:65px' in r and '<script' not in r
 for key,expected in [('KUNDARI_GLASGOW_HTML',5),('KUNDARI_FLUIDS_HTML',12)]:
  sample=os.environ.get(key)
  if not sample:continue
  html=Path(sample).read_text()
  page.evaluate("""async ({html,name})=>{await __import26(new File([html],name,{type:'text/html'}));}""",{'html':html,'name':Path(sample).name})
  page.wait_for_selector('#editor .k9927-rich')
  check=page.evaluate("""html=>{const original=new DOMParser().parseFromString(html,'text/html').querySelector('main'), imported=document.querySelector('#editor .k9927-rich main');return {images:imported.querySelectorAll('img').length,missing:imported.querySelectorAll('.k9926-missing').length,originalText:original.textContent,importedText:imported.textContent,tables:imported.querySelectorAll('table').length,originalTables:original.querySelectorAll('table').length,presentation:imported.querySelectorAll('table[role=presentation]').length,originalPresentation:original.querySelectorAll('table[role=presentation]').length,decoded:[...imported.querySelectorAll('img')].every(i=>i.complete&&i.naturalWidth>0)} }""",html)
  assert check['images']==expected and check['missing']==0 and check['decoded'],key
  assert check['tables']==check['originalTables'] and check['presentation']==check['originalPresentation'],key
  assert check['originalText']==check['importedText'],key
  assert page.evaluate("__state().notes.find(n=>n.html.includes('k9927-rich')&&n.title===document.querySelector('#editor .k9927-rich h1').textContent.trim())?.titleStyle540.hidden"),key
  page.locator('#editor .k9927-rich h1').first.scroll_into_view_if_needed()
  page.screenshot(path=str(output/('Kundari-09928-'+key.split('_')[1].lower()+'.png')))
  print('PASS:',key,expected,'images, all tables and text preserved')
 b.close()
