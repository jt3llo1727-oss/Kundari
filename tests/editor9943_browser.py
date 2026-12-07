from playwright.sync_api import sync_playwright
from pathlib import Path
import re,base64,json
assets={}
root=Path(__file__).resolve().parents[1]/'public'
output=Path(__import__('os').environ.get('KUNDARI_TEST_OUTPUT','artifacts/editor9943'));output.mkdir(parents=True,exist_ok=True)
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
 b=p.chromium.launch(executable_path=__import__('os').environ.get('KUNDARI_CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--disable-software-rasterizer','--use-gl=disabled','--no-zygote','--single-process']);page=b.new_page(viewport={'width':1440,'height':900});page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content('<link rel="icon" href="data:,"/><style>'+ (root/'styles.css').read_text().replace('assets/kundari-official-mask544.png','data:image/png;base64,'+base64.b64encode((root/'assets/kundari-official-mask544.png').read_bytes()).decode()).replace('assets/composition-seamless.png','data:image/png;base64,'+base64.b64encode((root/'assets/composition-seamless.png').read_bytes()).decode())+'</style><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>');page.evaluate('''async ({sources,assets,welcome})=>{const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){prop.set.call(this,assets[v]||v)}});const map=new Map();window.__saved=undefined;const ls=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>ls.get(k)??null,setItem:(k,v)=>ls.set(k,v),removeItem:k=>ls.delete(k)}});new MutationObserver(()=>{for(const i of document.images){const a=i.getAttribute('src');if(assets[a])i.src=assets[a];}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});window.fetch=async (u,opts)=>{if(window.__accountMock&&String(u).includes('/api/account/')){let d={};if(String(u).endsWith('/status'))d={account:{email:'demo@example.test'},mode:'local',providers:{},...(window.__founderMock?{role:'founder',founderEligible:true,accountLabel:'kundari.ceo',passwordAccount:true,financeAdmin950:true}:{})};else if(String(u).endsWith('/snapshot/meta'))d={revision:null,updated:null};else if(String(u).endsWith('/snapshot/history'))d={revisions:[]};return Response.json(d)}if(String(u).includes('/api/region910/rates'))return Response.json({source:'ECB',date:new Date().toISOString().slice(0,10),rates:{EUR:1,MXN:20,USD:1.1}});if(String(u).includes('/api/kairumi/generate'))return new Response(JSON.stringify({text:'Revisión simulada: compara las cavidades con el fragmento.'}));const a=welcome[String(u).split('/').pop()];return a?new Response(Uint8Array.from(atob(a),c=>c.charCodeAt(0))):new Response('{}',{status:404})};function url(n){if(map.has(n))return map.get(n);let s=sources[n];if(!s)throw Error(n);s=s.replace(/(from\\s*['"]|import\\s*['"])(\\.\\/[^'"]+)(['"])/g,(_,a,b,c)=>a+url(b.slice(2))+c);const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));map.set(n,u);return u;}await import(url('app.js'));}''',{'sources':sources,'assets':assets,'welcome':welcome})

 page.wait_for_selector('#k900-first form',timeout=8000);page.locator('#k900-first button').click();page.wait_for_selector('.ki-entry-card');page.locator('[data-action=identity-local]').click();page.locator('[data-action=onboard-finish]').click();page.wait_for_selector('.k538-tour');page.locator('[data-tour=done]').click();page.locator('[data-tour=pause]').click()
 page.evaluate("window.__accountMock=true;__setFree();__newNote()")




 # Real editor with disposable fixture; no account data or live writes.
 page.wait_for_selector('[data-editor9943=true]')
 def open_tab(name):
  b=page.locator('.k9949-nav-tab[data-id='+name+']')
  if b.get_attribute('aria-expanded')!='true': b.click()
 for width,height in [(1440,900),(834,1194),(390,844),(320,700)]:
  page.set_viewport_size({'width':width,'height':height})
  open_tab('start')
  side=page.locator('.k9943-sidebar')
  assert side.is_visible(),width
  assert side.locator('.k9943-section').count()==5
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),width
  assert side.evaluate('el=>el.scrollWidth<=el.clientWidth+1'),width
  assert side.locator('.k9943-swatches button').count()==12
  page.screenshot(path=str(output/f'inicio-{width}.png'))
  page.locator('.k9949-nav-tab[data-id=insert]').click()
  assert side.locator('[data-category9933=insert]').is_visible()
  assert not side.locator('.k9943-home').is_visible()
  page.locator('.k9949-nav-tab[data-id=insert]').click()
  assert not side.is_visible()
 page.set_viewport_size({'width':1440,'height':900})
 open_tab('start')
 rev=page.locator('.k9943-section').filter(has=page.locator('.k9949-proof'))
 rev.locator('summary').first.click()
 assert rev.locator('select').input_value()=='es'
 assert rev.locator('select').evaluate('x=>x.clientWidth>160')
 for name in ['spell','auto','grammar','writing']:
  switch=rev.locator('[name='+name+']')
  previous=switch.is_checked();switch.click();assert switch.is_checked()!=previous;switch.click()
 rev.get_by_text('Mi diccionario',exact=True).click()
 rev.get_by_role('textbox',name='Nueva palabra').fill('Electrocardiograma')
 rev.get_by_role('button',name='Agregar palabra').click()
 assert rev.locator('.k9949-dict-list').get_by_text('Electrocardiograma',exact=True).is_visible()
 rev.get_by_role('button',name='Eliminar Electrocardiograma').click()
 assert rev.locator('.k9949-dict-list').get_by_text('Electrocardiograma',exact=True).count()==0
 page.screenshot(path=str(output/'revision-1440.png'))
 page.set_viewport_size({'width':1440,'height':900})
 open_tab('insert')
 gallery=page.locator('[data-category9933=insert] .k9945-gallery')
 assert gallery.is_visible()
 assert gallery.locator('.k9945-quick button').count()==4
 assert gallery.locator('.k9945-group[open]').count()==2
 for width,height in [(1440,900),(834,1194),(390,844),(320,700)]:
  page.set_viewport_size({'width':width,'height':height})
  assert page.locator('.k9949-nav > .k9949-nav-tab').count()==6
  sizes=page.locator('.k9949-nav > .k9949-nav-tab').evaluate_all('xs=>xs.map(x=>x.getBoundingClientRect().width)')
  assert max(sizes)-min(sizes)<2, (width,sizes)
  assert gallery.evaluate('e=>e.scrollWidth<=e.clientWidth+1'),width
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),width
  page.screenshot(path=str(output/f'insertar-{width}.png'))
 page.set_viewport_size({'width':1440,'height':900})
 open_tab('view')
 view=page.locator('.k9948-view')
 assert view.is_visible()
 assert page.locator('.k9948-search-trigger').count()==1
 assert page.locator('.k9943-doc-list > .k9943-doc-add').count()==1
 assert page.locator('.k9943-documents .k9929-panel-tools').count()==0
 for width,height in [(1440,900),(834,1194),(390,844),(320,700)]:
  page.set_viewport_size({'width':width,'height':height})
  assert view.evaluate('e=>e.scrollWidth<=e.clientWidth+1'),width
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),width
  page.screenshot(path=str(output/f'vista-{width}.png'))
 page.set_viewport_size({'width':1440,'height':900})
 page.locator('.k9948-search-trigger').click()
 assert page.locator('.k9948-search-pop').is_visible()
 page.locator('.k9948-search-pop input').fill('xyz-ningun-resultado')
 page.wait_for_timeout(200)
 assert 'No se encontraron' in page.locator('.k9948-search-results').inner_text()
 page.keyboard.press('Escape')
 assert not page.locator('.k9948-search-pop').is_visible()
 view.get_by_role('button',name='Doble página',exact=True).click()
 assert page.locator('.writing-workspace').get_attribute('data-view9948')=='double'
 view.get_by_role('button',name='Continua',exact=True).click()
 assert page.locator('.writing-workspace').get_attribute('data-view9948')=='normal'
 open_tab('design')
 design=page.locator('.k9946-design')
 assert design.is_visible()
 assert design.locator('.k9945-group[open]').count()==1
 assert page.locator('.k9932-modes').count()==1
 assert page.locator('.k9943-documents .k9932-modes').count()==0
 assert page.locator('.k9949-nav').evaluate('e=>e.getBoundingClientRect().width<=721')
 for width,height in [(1440,900),(834,1194),(390,844),(320,700)]:
  page.set_viewport_size({'width':width,'height':height})
  assert design.evaluate('e=>e.scrollWidth<=e.clientWidth+1'),width
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),width
  page.screenshot(path=str(output/f'diseno-{width}.png'))
 page.set_viewport_size({'width':1440,'height':900})
 design.get_by_role('button',name='Cuadriculada',exact=True).click()
 assert page.locator('.editor-wrap').get_attribute('data-paper')=='grid'
 design.get_by_role('searchbox').fill('Botánico')
 design.get_by_role('button',name='Botánico',exact=True).click()
 assert page.locator('.editor-wrap').get_attribute('data-k315-backdrop')=='botanic'
 design.get_by_role('searchbox').fill('')
 open_tab('insert')
 gallery.get_by_role('searchbox').fill('gráficas')
 assert gallery.locator('[data-insert9945=chart]').is_visible()
 assert not gallery.locator('[data-insert9945=columns]').is_visible()
 gallery.get_by_role('searchbox').fill('')
 gallery.get_by_role('button',name='Columnas',exact=True).click()
 panel=page.locator('.k9940-panel')
 assert panel.is_visible() and not page.locator('#modal').is_visible()
 panel.locator('[name=layout][value="4"]').check()
 panel.locator('[name=gap]').fill('18')
 panel.locator('[name=divider]').check()
 panel.get_by_role('button',name='Insertar',exact=True).click()
 assert page.locator('#editor .k16-cols-4 > .k16-col').count()==4
 gallery.get_by_role('button',name='Tabla',exact=True).click()
 panel.locator('[data-r="4"][data-c="5"]').click()
 panel.get_by_role('button',name='Insertar tabla').click()
 assert page.locator('#editor .k338-table tr').count()==4
 assert page.locator('#editor .k338-table tr').first.locator('th').count()==5
 gallery.get_by_role('button',name='Mapas mentales',exact=True).click()
 panel.locator('[name=title]').fill('Concepto')
 panel.locator('[name=nodes]').fill('Uno\nDos')
 panel.get_by_role('button',name='Insertar mapa').click()
 assert page.locator('#editor .k33-block').count()==1
 open_tab('draw')
 draw=page.locator('.k9947-draw')
 assert draw.is_visible()
 assert draw.locator('[data-tool9947]').count()==12
 assert draw.locator('[data-inkcolor]').count()==12
 assert draw.locator('.k9932-modes').count()==1
 for width,height in [(1440,900),(834,1194),(390,844),(320,700)]:
  page.set_viewport_size({'width':width,'height':height})
  assert draw.evaluate('e=>e.scrollWidth<=e.clientWidth+1'),width
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),width
  page.screenshot(path=str(output/f'dibujar-{width}.png'))
 page.set_viewport_size({'width':1440,'height':900})
 draw.get_by_role('button',name='Pincel',exact=True).click()
 draw.locator('[data-inkcolor="#315fc4"]').click()
 draw.locator('[data-pref=size]').evaluate("(e)=>{e.value=15;e.dispatchEvent(new Event('input',{bubbles:true}))}")
 draw.get_by_role('button',name='Abrir cuaderno de dibujo').click()
 assert page.locator('[data-tool=brush]').get_attribute('aria-pressed')=='true'
 assert page.locator('#ki-color').input_value()=='#315fc4'
 assert page.locator('#ki-size').input_value()=='15'
 canvas=page.locator('#ki-board')
 bb=canvas.bounding_box()
 page.mouse.move(bb['x']+30,bb['y']+30);page.mouse.down();page.mouse.move(bb['x']+90,bb['y']+90,steps=8);page.mouse.up()
 assert page.evaluate('__state().notes.find(n=>n.ink)?.ink.strokes.some(s=>s.tool==="brush"&&s.color==="#315fc4"&&s.width===15)')
 page.locator('[data-ki-page=add]').click()
 assert page.locator('#ki-size').input_value()=='15'
 page.locator('[data-ink=close]').click()
 open_tab('study')
 study=page.locator('.k9947-study')
 assert study.is_visible()
 for width,height in [(1440,900),(834,1194),(390,844),(320,700)]:
  page.set_viewport_size({'width':width,'height':height})
  assert study.evaluate('e=>e.scrollWidth<=e.clientWidth+1'),width
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),width
  page.screenshot(path=str(output/f'estudiar-{width}.png'))
 page.set_viewport_size({'width':1440,'height':900})
 study.get_by_role('button',name='Verdadero o falso',exact=True).click()
 panel.locator('[name=prompt]').fill('Pregunta de prueba')
 panel.locator('[name=correct]').select_option('2')
 panel.get_by_role('button',name='Guardar pregunta').click()
 assert page.evaluate('__state().studyData.questions.some(q=>q.prompt==="Pregunta de prueba"&&q.kind==="boolean"&&q.answer==="Falso")')
 open_tab('start')
 page.locator('#editor').evaluate("e=>{e.innerHTML='<p>Texto de prueba</p>';e.dispatchEvent(new Event('input',{bubbles:true}));e.focus();const r=document.createRange();r.selectNodeContents(e.firstElementChild);getSelection().removeAllRanges();getSelection().addRange(r);document.dispatchEvent(new Event('selectionchange'));}")
 field=page.locator('#k568-font-size')
 field.fill('24');field.press('Enter')
 assert page.locator('#editor').evaluate("e=>[...e.querySelectorAll('span')].some(n=>n.style.fontSize==='24pt'&&n.textContent==='Texto de prueba')")
 page.get_by_role('button',name='Aumentar tamaño de letra',exact=True).click()
 assert page.locator('#editor').evaluate("e=>[...e.querySelectorAll('span')].some(n=>n.style.fontSize==='25pt'&&n.textContent==='Texto de prueba')")
 page.get_by_role('button',name='Reducir tamaño de letra',exact=True).click()
 assert field.input_value()=='24'
 page.locator('.k9943-swatches').first.get_by_role('button',name='Aplicar #d8413b',exact=True).click()
 assert page.locator('#editor').evaluate("e=>[...e.querySelectorAll('span,font')].some(n=>n.style.color==='rgb(216, 65, 59)'||n.getAttribute('color')==='#d8413b')")
 page.locator('.k9943-section').filter(has_text='Estilos de escritura').locator('summary').first.click()
 page.locator('.k9943-style-group').filter(has_text='Decorativos').locator('summary').click()
 page.get_by_role('button',name='Aplicar Línea inferior',exact=True).click()
 assert page.locator('#editor h2').count()>0
 assert page.locator('#editor h2').first.evaluate("e=>e.style.borderBottomStyle==='solid'")
 page.locator('.k9943-section').filter(has_text='Revisión').locator('summary').first.click()
 page.locator('.k9944-review-group').filter(has_text='Buscar y reemplazar').locator('summary').click()
 assert page.locator('.k9944-review-group[open] .k9936-find').is_visible()
 assert page.locator('.k9943-sidebar').is_visible()
 page.locator('.k9944-review-group [name=query]').fill('prueba')
 assert '1 de 1' in page.locator('.k9944-review-group [role=status]').inner_text()
 page.locator('.k9944-review-group [name=replacement]').fill('texto')
 page.locator('.k9944-review-group [data-find=one]').click()
 assert 'texto' in page.locator('#editor').inner_text()
 page.locator('.k9944-review-group[open] summary').click()
 assert page.locator('.k9943-sidebar').is_visible()
 page.evaluate('__newNote()')
 assert page.locator('.k9943-doc-tab').count()>=2
 count=page.locator('.k9943-doc-tab').count()
 page.locator('.k9943-doc-tab').first.locator('.k9943-doc-close').click()
 assert page.locator('.k9943-doc-tab').count()==count-1
 page.locator('.k9943-reopen summary').click()
 page.locator('.k9943-reopen button').first.click()
 assert page.locator('.k9943-doc-tab').count()==count
 assert not errors,errors
 b.close()
 print('Editor lateral: pruebas reales completas.')
