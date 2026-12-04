"""Isolated real Studio module with fake authenticated endpoint; no credentials or payment calls."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'public'
output=Path(os.environ.get('KUNDARI_SCREENSHOTS','/tmp/k55screens'));output.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--single-process'])
 page=b.new_page(viewport={'width':1000,'height':850});page.set_default_timeout(5000)
 page.set_content('<style>'+ (root/'styles.css').read_text()+'</style><main style="max-width:800px;margin:20px auto;padding:12px"><div id="studio"></div></main>')
 page.evaluate('''async source=>{const module=await import(URL.createObjectURL(new Blob([source],{type:'text/javascript'})));window.changes=[];window.settings={monthly:300,daily:30,enabled:true,quotas:{free:{quick:150,advanced:5},premium:{quick:1000,advanced:75},pro:{quick:2500,advanced:200}}};module.mountStudio9939(document.querySelector('#studio'),async(path,method,data)=>{if(path!=='kairumi/studio'||method!=='POST'||data.secret!=='fixture-not-a-real-secret-1234567890')throw Error('No autorizado');if(data.change){window.changes.push(data.change);window.settings=structuredClone(data.change);}return {period:'2026-12',settings:window.settings,knownMicroMXN:0,uncertainMicroMXN:0,todayMicroMXN:0,successful:0,failed:0,pending:0,alerts:[],byTier:{}};});}''',(root/'studio9939.js').read_text())
 page.locator('[name=secret]').fill('fixture-not-a-real-secret-1234567890');page.locator('button[value=read]').click();page.wait_for_selector('button[value=change]:visible');assert page.locator('[name=freeQuick]').input_value()=='150';assert page.locator('[name=secret]').input_value()==''
 page.locator('[name=freeQuick]').fill('175');page.locator('[name=secret]').fill('fixture-not-a-real-secret-1234567890');page.on('dialog',lambda d:d.accept());page.locator('button[value=change]').click();page.wait_for_function('window.changes.length===1');assert page.evaluate('window.changes[0].quotas.free.quick')==175;assert page.locator('[name=secret]').input_value()==''
 page.screenshot(path=str(output/'Kundari-09955-studio.png'),full_page=True);page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(output/'Kundari-09955-studio-movil.png'),full_page=True);b.close()
 print('PASS Studio: consultar, editar cuotas, enviar configuración, borrar secreto y ancho móvil; servidor simulado')
