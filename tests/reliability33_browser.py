# A real IndexedDB origin in Chromium. Route the exact local static files without a network server.
from pathlib import Path
from playwright.sync_api import sync_playwright
import mimetypes,json
root=Path(__file__).resolve().parents[1]/'public'
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);ctx=browser.new_context(viewport={'width':1440,'height':1000},accept_downloads=True,service_workers='block');page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 def route(r):
  from urllib.parse import urlparse
  path=urlparse(r.request.url).path.lstrip('/') or 'index.html';f=root/path
  if not f.is_file():r.fulfill(status=404,body='');return
  typ='application/javascript' if f.suffix=='.js' else mimetypes.guess_type(f.name)[0] or 'application/octet-stream'
  r.fulfill(status=200,content_type=typ,body=f.read_bytes())
 ctx.route('https://kundari.test/**',route)
 page.goto('https://kundari.test/');page.wait_for_timeout(500)
 # Real storage test uses same origin and actual storage module, not a stub.
 result=page.evaluate('''async()=>{const st=await import('/storage.js'),m=await import('/model.js');const s=m.initial();s.profile.name='Estudiante';s.profile.onboarded=true;s.profile.pet='Sin mascota';s.notes=[{...m.makeNote('Apunte protegido'),html:'<p>Texto de prueba</p>'}];s.files=[{id:'f33',name:'prueba.txt',type:'text/plain'}];await st.replaceAll(s,[['f33',new Blob(['contenido'],{type:'text/plain'})]]);const before=await st.readWorkspaceSnapshot();const ms=await st.probeStorage33();const after=await st.readWorkspaceSnapshot();if(JSON.stringify(before.state)!==JSON.stringify(after.state)||await after.entries[0][1].text()!=='contenido')throw Error('datos modificados');try{await st.replaceAll(s,[['f33',new Blob(['otro'])],['bad',()=>{}]]);throw Error('debió fallar')}catch(e){if(e.message==='debió fallar')throw e;}const restored=await st.readWorkspaceSnapshot();if(await restored.entries[0][1].text()!=='contenido')throw Error('rollback falló');return {notes:after.state.notes.length,ms,rollback:true};}''')
 print('real IndexedDB',result,flush=True)
 page.reload();page.wait_for_timeout(800);page.locator('[data-action="go"][data-id="settings"]').first.click();page.locator('[href="#k287-data"]').click();page.locator('[data-action="storage-probe33"]').click();page.get_by_text('Escritura, lectura y eliminación de prueba: correctas.').wait_for();page.screenshot(path='/mnt/data/Kundari-v0.33-Almacenamiento.png');page.locator('#modal [data-action="close"]').click()
 with page.expect_download() as d:page.locator('[data-action="backup"]').click()
 backup=json.loads(Path(d.value.path()).read_text());assert backup['integrity33']['algorithm']=='SHA-256';assert backup['state']['notes'][0]['title']=='Apunte protegido';assert 'f33' in backup['blobs'];
 print('PASS: actual IndexedDB transaction, rollback, probe, backup download and persisted reload; errors:',errors);assert not errors,errors;browser.close()
