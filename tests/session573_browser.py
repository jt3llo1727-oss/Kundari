import os, tempfile, subprocess, time, urllib.request, pathlib, socket
from playwright.sync_api import sync_playwright
root=pathlib.Path.cwd(); sock=socket.socket();sock.bind(('127.0.0.1',0));port=sock.getsockname()[1];sock.close();base=f'http://127.0.0.1:{port}'; env=dict(os.environ,PORT=str(port),HOST='127.0.0.1',KUNDARI_FOUNDER_EMAIL='owner@example.test',KUNDARI_FOUNDER_SECRET='example-secret-only-test-573-1234567890')
with tempfile.TemporaryDirectory() as d:
 env['KUNDARI_DATA_DIR']=d
 server=None
 def start():
  global server
  server=subprocess.Popen(['node','server.mjs'],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  for _ in range(60):
   try:
    if urllib.request.urlopen(base+'/release.json',timeout=1).status==200:return
   except Exception:time.sleep(.1)
  raise RuntimeError('Server unavailable')
 def stop():
  if server and server.poll() is None:server.terminate();server.wait(5)
 try:
  start()
  with sync_playwright() as p:
   b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);ctx=b.new_context(service_workers='block');page=ctx.new_page();page.set_default_timeout(10000)
   page.goto(base+'/',wait_until='domcontentloaded',timeout=12000);page.locator('#ki-entry-form').wait_for();page.locator('[data-action=identity-switch]').click();page.locator('#ki-email').fill('owner@example.test');page.locator('#ki-user').fill('owner.test');page.locator('#ki-password').fill('example-password-573-valid');page.locator('#ki-repeat').fill('example-password-573-valid');page.locator('#ki-entry-form button[type=submit]').click();page.wait_for_function("async()=>!!(await (await fetch('/api/account/status')).json()).account");page.locator('[data-action=onboard-finish]').wait_for(timeout=15000);page.locator('[data-action=onboard-finish]').click();page.wait_for_timeout(500);stop();start();page.reload(wait_until='domcontentloaded');page.wait_for_function("async()=>!!(await (await fetch('/api/account/status')).json()).account");page.wait_for_selector('[data-action=account-open]',state='attached',timeout=15000);assert page.locator('#ki-entry-form').count()==0
   # Explicit cookie loss: show recovery rather than guest workspace. Mock rejection of cookie storage by returning no account on status.
   ctx.clear_cookies();page.reload(wait_until='domcontentloaded');page.locator('.k573-recovery').wait_for();page.route('**/api/account/status',lambda r:r.fulfill(json={'account':None}));page.locator('#ki-id').fill('owner@example.test');page.locator('#ki-password').fill('example-password-573-valid');page.locator('#ki-entry-form button[type=submit]').click();page.get_by_text('La contraseña fue aceptada, pero no se pudo confirmar la sesión.',exact=False).wait_for();assert page.locator('.k573-recovery').is_visible();page.unroute('**/api/account/status');page.locator('#k573-retry').click();page.wait_for_selector('[data-action=account-open]',state='attached',timeout=15000);assert page.locator('.k573-recovery').count()==0
   print('PASS browser real Chromium: registration, reload, server restart, recovery and failed cookie confirmation, successful recovery');b.close()
 finally:stop()
