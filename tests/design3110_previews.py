from playwright.sync_api import sync_playwright
from pathlib import Path
import re,json
root=Path(__file__).resolve().parents[1]/'public'
import tempfile
out=Path(tempfile.mkdtemp(prefix='kundari36-'))
mods={f.name:re.sub(r"(['\"])\./([\w.-]+\.js)\1",lambda m:m[1]+'kd-'+m[2]+m[1],f.read_text()) for f in root.glob('*.js') if f.name!='sw.js'}
mods['storage.js']='''export const load=async()=>structuredClone(globalThis.__saved);export const save=async x=>{globalThis.__saved=structuredClone(x)};export const putBlob=async()=>{};export const getBlob=async()=>null;export const delBlob=async()=>{};export const replaceAll=async x=>save(x);'''
mods['app.js']+='\nwindow.__go=go;window.__open=openNote;window.__state=()=>state;window.__act=action;window.__sanitize=sanitize;window.__render=render;window.__insert=proInsertBlock;window.__mount=k24Mount;'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True);page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept('Concepto clave') if d.type=='prompt' else d.accept());page.set_content('<html><head></head><body><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div></body></html>');page.add_style_tag(content=(root/'styles.css').read_text());
 page.evaluate('''mods=>{globalThis.__saved={version:1,profile:{name:'Estudiante',role:'Estudiante',theme:'burgundy',pet:'Sin mascota',petName:'Kiremi',petMotion:'walk',petSize:96,personality:'Amigable',onboarded:true},folders:[],notes:[{id:'demo-note',title:'Cuaderno de diseño',folder:'',html:'<h2>Apuntes creativos</h2><p>Ideas, formas y anotaciones de estudio.</p>',mode:'continuous',updated:Date.now(),favorite:false}],tasks:[],cards:[],files:[],audio:[]};const imports={};for(const [name,src] of Object.entries(mods))imports['kd-'+name]=URL.createObjectURL(new Blob([src],{type:'text/javascript'}));const m=document.createElement('script');m.type='importmap';m.textContent=JSON.stringify({imports});document.head.append(m);const s=document.createElement('script');s.type='module';s.textContent='import "kd-app.js"';document.head.append(s)}''',mods)
 page.wait_for_function('typeof window.__open==="function"');page.evaluate('__go("market")');page.locator('#mk-results .mk-card').first.wait_for();assert page.locator('#mk-results .mk-card:has(.k36-mode)').count()==30
 page.locator('#mk-tool317').select_option('Calculadora');assert page.locator('#mk-results .mk-card').count()>=2;assert all('Calculadora' in t for t in page.locator('#mk-results .mk-card .mk-body>p').all_text_contents());page.locator('#mk-tool317').select_option('')
 for i in range(1,31):
  button=page.locator(f'[data-mk="preview"][data-key="official-{i}"]');button.scroll_into_view_if_needed();button.click();d=page.locator('.k317-viewer');assert d.is_visible();assert page.locator('.k317-viewer .k36-paper').count()==1
  page.locator('[data-mk="zoom317"][data-key="all"]').click();page.wait_for_timeout(60);dims=page.locator('.k317-viewer .mk-preview-content').evaluate('e=>({ch:e.clientHeight,sh:e.scrollHeight,cw:e.clientWidth,sw:e.scrollWidth})');assert dims['sh']<=dims['ch']+3,(i,dims);assert dims['sw']<=dims['cw']+3,(i,dims)
  if i in (1,5,20,26,27): page.screenshot(path=f'/mnt/data/Kundari-v0.31.10-Plantilla-{i:02}.png')
  if i==1:
   page.locator('[data-mk="zoom317"][data-key="width"]').click();page.wait_for_timeout(100);page.screenshot(path='/mnt/data/Kundari-v0.31.10-Visor.png')
  page.keyboard.press('Escape');assert page.locator('.k317-viewer').count()==0;assert button.evaluate('e=>document.activeElement===e')
 page.set_viewport_size({'width':390,'height':844});page.locator('#mk-query').fill('Guía de examen');page.locator('[data-mk="preview"][data-key="official-4"]').click();page.locator('[data-mk="zoom317"][data-key="all"]').click();page.wait_for_timeout(100);page.screenshot(path='/mnt/data/Kundari-v0.31.10-Movil.png');page.locator('[data-mk="close-preview"]').click();assert not errors,errors;print('PASS: all 30 full previews fit, zoom, escape, focus restore, mobile.');b.close()
