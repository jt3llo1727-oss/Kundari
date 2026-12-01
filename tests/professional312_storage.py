from playwright.sync_api import sync_playwright
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'public'
# Use an intercepted origin, not a remote server. Real Chromium IndexedDB, no storage mock.
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page();page.set_default_timeout(5000)
 def route(r):
  path=r.request.url.split('https://kundari.test/',1)[-1]
  if not path:r.fulfill(status=200,content_type='text/html',body='<html><body>Storage check</body></html>')
  elif path in ['storage.js','refinement305.js','model.js','editor-tools.js','creative.js','alpha32.js','reliability.js','audio-learning-model.js','audio-model.js'] and (root/path).is_file():r.fulfill(status=200,content_type='application/javascript',body=(root/path).read_text())
  else:r.abort()
 page.route('https://kundari.test/**',route);page.goto('https://kundari.test/',wait_until='domcontentloaded',timeout=8000)
 page.evaluate('''async()=>{const s=await import('/storage.js');await s.save({notes:[{id:'demo',title:'Persistencia',html:'<p>Contenido protegido</p>'}]});await s.putBlob('file',new Blob(['archivo original'],{type:'text/plain'}));}''')
 page.reload(wait_until='domcontentloaded',timeout=8000)
 result=page.evaluate('''async()=>{const s=await import('/storage.js');const data=await s.load();const blob=await s.getBlob('file');return [data.notes[0].html,await blob.text()];}''')
 assert result==['<p>Contenido protegido</p>','archivo original'],result
 print('PASS: real IndexedDB state and blob across reload at intercepted origin.');b.close()
