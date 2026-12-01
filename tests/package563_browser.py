from pathlib import Path
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
root=Path(__file__).resolve().parents[1]/'public'
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(root)))
Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/release.json'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process'])
 ctx=b.new_context()
 a=ctx.new_page();c=ctx.new_page()
 for page in [a,c]:
  page.goto(url);page.evaluate("async()=>{window.s=await import('./storage.js');window.initial=(await import('./model.js')).initial;await s.load();}")
 a.evaluate("async()=>{let x=initial();x.profile.audit563='first';await s.save(x);await s.putBlob('test',new Blob(['preserve']));}")
 assert c.evaluate('s.workspaceConflict563()')
 # Diagnostic reads must not reset the expected revision.
 assert c.evaluate("async()=> (await s.load()).profile.audit563")=='first'
 for operation in ["s.save(initial())","s.saveWithDeletedBlobs(initial(),['test'])","s.replaceAll(initial(),[])"]:
  assert c.evaluate(f"async()=>{{try{{await {operation};return 'unexpected'}}catch(e){{return e.code}}}}")=='WORKSPACE_CONFLICT'
 assert a.evaluate("async()=>await (await s.getBlob('test')).text()")=='preserve'
 assert a.evaluate("async()=> (await s.load()).profile.audit563")=='first'
 a.evaluate("async()=>{const x=await s.load();x.profile.audit563='second';await s.save(x);}")
 c.reload();c.evaluate("async()=>{window.s=await import('./storage.js');const x=await s.load();x.profile.audit563='third';await s.save(x);}")
 assert c.evaluate("async()=> (await s.load()).profile.audit563")=='third'
 assert a.evaluate('s.workspaceConflict563()')
 print('PASS actual IndexedDB: stale save, delete and restore rejected; diagnostic read does not reset; reload permits valid save; binary preserved.')
 b.close()
