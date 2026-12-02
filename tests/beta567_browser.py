from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parents[1]/'public'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process']);page=b.new_page(viewport={'width':950,'height':1250},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content('<style>'+ (root/'styles.css').read_text()+'</style><main id="beta" class="k567-beta" style="margin:24px auto;padding:24px;border:1px solid #ddd;border-radius:18px"></main>')
 page.evaluate('''async source=>{window.beta=await import(URL.createObjectURL(new Blob([source],{type:'text/javascript'})));const map=new Map();window.storage={getItem:k=>map.get(k),setItem:(k,v)=>map.set(k,v)};window.mount=()=>{const root=document.querySelector('#beta');root.replaceChildren();beta.mountBeta567(root,{storage});};mount();}''',(root/'beta567.js').read_text())
 page.locator('[name=device]').select_option('mac');page.locator('[name=browser]').select_option('safari');page.locator('[name=open]').select_option('pass');page.locator('[name=note]').select_option('fail');page.locator('[name=comment]').fill('Ejemplo ficticio: revisar desplazamiento.');page.evaluate('mount()');assert page.locator('[name=note]').input_value()=='fail';assert page.get_by_text('2/15 revisadas').is_visible()
 with page.expect_download() as dl:page.get_by_role('button',name='Descargar informe').click()
 r=json.loads(Path(dl.value.path()).read_text());assert r['checks'][1]['result']=='fail';assert r['device']=='mac';assert r['comment'].startswith('Ejemplo ficticio');assert set(r)=={'schema','release','device','browser','checks','comment','severity','summary'}
 page.locator('[name=severity]').select_option('p1');assert page.get_by_text('Detén el piloto:',exact=False).is_visible();page.screenshot(path='/mnt/data/Kundari-0700-beta-950.png',full_page=True)
 page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path='/mnt/data/Kundari-0700-beta-390.png',full_page=True);page.on('dialog',lambda d:d.accept());page.get_by_role('button',name='Reiniciar revisión').click();assert page.locator('[name=note]').input_value()=='';assert not errors,errors;print('PASS: beta checklist, simulated storage persistence, actual JSON download, mobile layout, reset.');b.close()
