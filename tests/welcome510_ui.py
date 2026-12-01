"""Integration test with real HTTP server and browser storage; isolated profile."""
from pathlib import Path
import os, subprocess, time, tempfile, urllib.request
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
output=Path('/mnt/data'); output.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
 env={**os.environ,'PORT':'45107','HOST':'127.0.0.1','KUNDARI_DATA_DIR':tmp}
 proc=subprocess.Popen(['node','server.mjs'],cwd=root,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 try:
  url='http://127.0.0.1:45107/'
  for _ in range(40):
   try:
    urllib.request.urlopen(url,timeout=0.5).close();break
   except Exception:time.sleep(.15)
  else:raise RuntimeError('Server unavailable')
  with sync_playwright() as p:
   b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process'])
   page=b.new_page(viewport={'width':1440,'height':1050});page.set_default_timeout(7000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   page.goto(url,wait_until='domcontentloaded');page.locator('[data-action=identity-local]').click()
   for _ in range(3):page.locator('[data-action=onboard-next]').click()
   page.locator('[data-action=onboard-enter]').click();page.locator('[data-action=w510-help]').click();page.wait_for_selector('.w510-hub')
   assert page.locator('[data-action=w510-install]').count()==1
   page.screenshot(path=str(output/'Kundari-v0.51.0-Bienvenida.png'))
   page.locator('[data-action=w510-start]').click();page.wait_for_selector('.w510-target');assert '1 / 5' in page.locator('.w510-tour-top').inner_text();page.locator('[data-w510=next]').click();page.wait_for_selector('.w510-target');assert '2 / 5' in page.locator('.w510-tour-top').inner_text();page.locator('[data-w510=skip]').last.click();assert page.locator('.w510-tour').count()==0
   # Return from library via home and the same real welcome control.
   page.locator('button.brand').click();page.locator('[data-action=w510-help]').click();page.locator('[data-action=w510-install]').click();page.wait_for_selector('[data-action=w510-note]');assert page.locator('[data-action=w510-install]').count()==0;page.screenshot(path=str(output/'Kundari-v0.51.0-Clase.png'))
   page.locator('[data-action=w510-start]').click();page.wait_for_selector('.w510-target');assert '1 / 10' in page.locator('.w510-tour-top').inner_text();page.locator('[data-w510=next]').click();page.wait_for_selector('.w510-target');page.locator('.w510-target').click();page.wait_for_function("document.querySelector('.w510-tour-top')?.textContent.includes('3 / 10')");page.wait_for_selector('.w510-target');page.locator('.w510-target').click();page.wait_for_function("document.querySelector('.w510-tour-top')?.textContent.includes('4 / 10')");page.wait_for_selector('.w510-target');page.screenshot(path=str(output/'Kundari-v0.51.0-Guia.png'));page.locator('.w510-target').click();page.wait_for_selector('.v380-tools');assert page.locator('.w510-tour').is_hidden();page.get_by_role('button',name='Volver al apunte',exact=True).click();page.wait_for_function("document.querySelector('.w510-tour-top')?.textContent.includes('5 / 10') && !document.querySelector('.w510-tour').hidden");page.locator('[data-w510=next]').click();page.wait_for_selector('.w510-target');page.locator('.w510-target').click();page.wait_for_function("document.querySelector('.w510-tour-top')?.textContent.includes('7 / 10')");page.wait_for_selector('.w510-target');page.locator('.w510-target').click();page.wait_for_selector('#au-root');assert page.locator('.w510-tour').is_hidden();page.keyboard.press('Escape');page.wait_for_function("document.querySelector('.w510-tour-top')?.textContent.includes('8 / 10') && !document.querySelector('.w510-tour').hidden");page.wait_for_selector('.w510-target');page.locator('.w510-target').click();page.wait_for_function("document.querySelector('.w510-tour-top')?.textContent.includes('9 / 10')");page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(500);page.screenshot(path=str(output/'Kundari-v0.51.0-Movil.png'));page.locator('[data-w510=next]').click();page.locator('[data-w510=next]').click();assert page.locator('.w510-tour').count()==0
   page.reload(wait_until='domcontentloaded');page.wait_for_selector('body[data-view=home]');assert page.locator('[data-action=w510-help]').count()==0
   print('Onboarding without automatic demo, optional class installation, guide skip, real button steps, dialogs, completion persistence:',errors,flush=True);assert not errors;b.close()
 finally:
  proc.terminate();proc.wait(timeout=5)
