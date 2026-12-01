from playwright.sync_api import sync_playwright
from pathlib import Path
import re,json
root=Path(__file__).resolve().parents[1]/'public'
mods={f.name:re.sub(r"(['\"])\./([\w.-]+\.js)\1",lambda m:m[1]+'kd-'+m[2]+m[1],f.read_text()) for f in root.glob('*.js') if f.name!='sw.js'}
mods['storage.js']='''export const load=async()=>structuredClone(globalThis.__saved);export const save=async x=>{globalThis.__saved=structuredClone(x)};export const putBlob=async()=>{};export const getBlob=async()=>null;export const delBlob=async()=>{};export const replaceAll=async x=>save(x);'''
mods['app.js']+='\nwindow.__go=go;window.__open=openNote;window.__state=()=>state;window.__act=action;window.__sanitize=sanitize;window.__render=render;window.__insert=proInsertBlock;window.__mount=k24Mount;'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True);page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept('Concepto clave') if d.type=='prompt' else d.accept());page.set_content('<html><head></head><body><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div></body></html>');page.add_style_tag(content=(root/'styles.css').read_text());
 page.evaluate('''mods=>{globalThis.__saved={version:1,profile:{name:'Estudiante',role:'Estudiante',theme:'burgundy',pet:'Sin mascota',petName:'Kiremi',petMotion:'walk',petSize:96,personality:'Amigable',onboarded:true},folders:[],notes:[{id:'demo-note',title:'Cuaderno de diseño',folder:'',html:'<h2>Apuntes creativos</h2><p>Ideas, formas y anotaciones de estudio.</p>',mode:'continuous',updated:Date.now(),favorite:false},{id:'other-note',title:'Segundo apunte',folder:'',html:'<p>Segundo documento</p>',mode:'vertical',updated:Date.now(),favorite:false}],tasks:[],cards:[],files:[],audio:[]};const imports={};for(const [name,src] of Object.entries(mods))imports['kd-'+name]=URL.createObjectURL(new Blob([src],{type:'text/javascript'}));const m=document.createElement('script');m.type='importmap';m.textContent=JSON.stringify({imports});document.head.append(m);const s=document.createElement('script');s.type='module';s.textContent='import "kd-app.js"';document.head.append(s)}''',mods)
 page.wait_for_function('typeof window.__open==="function"');page.evaluate('__open("demo-note")');page.locator('#editor').wait_for()
 def insert(kind):
  page.evaluate('__act("ae-studio")');page.locator('[data-ae-tool=k45-'+kind+']').click();return page.locator('.k45-block').last
 c=insert('collection');assert c.locator('tbody tr').count()==3
 c.locator('[data-setting=filter]').select_option('Terminado');assert c.locator('tbody tr').count()==1
 c.locator('[data-setting=filter]').select_option('Todas');c.locator('[data-setting=view]').select_option('board');assert c.locator('.k45-card').count()==3
 c.locator('[data-row="1"][data-field=status]').select_option('Terminado');assert c.locator('.k45-board section').last.locator('.k45-card').count()==2
 c.scroll_into_view_if_needed();page.screenshot(path='/tmp/Kundari-v0.28.45-Colecciones.png')
 q=insert('checklist');q.locator('[data-check="0"]').check();assert q.locator('progress').get_attribute('value')=='1';q.scroll_into_view_if_needed();page.screenshot(path='/tmp/Kundari-v0.28.45-Progreso.png')
 s=insert('sync');s.locator('[data-body]').fill('Contenido compartido entre apuntes');s.locator('[data-body]').press('Tab')
 l=insert('links');l.locator('[data-link-choice]').select_option('other-note');l.locator('[data-link-add]').click();l.locator('[data-open=other-note]').click();assert page.locator('#note-title').input_value()=='Segundo apunte'
 page.evaluate('__act("ae-studio")');page.locator('[data-ae-tool=k45-reuse]').click();page.locator('[data-reuse45]').first.click();assert page.locator('[data-body]').input_value()=='Contenido compartido entre apuntes';page.locator('[data-body]').fill('Texto actualizado desde la segunda hoja');page.locator('[data-body]').press('Tab');page.locator('.k45-block').scroll_into_view_if_needed();page.screenshot(path='/tmp/Kundari-v0.28.45-Sincronizados.png')
 page.evaluate('__act("k45-related")');assert page.locator('[data-related45=demo-note]').count()==1;page.locator('[data-related45=demo-note]').click();assert page.locator('[data-body]').input_value()=='Texto actualizado desde la segunda hoja';assert page.locator('.k45-card').count()==3;assert page.locator('progress').get_attribute('value')=='1'
 with page.expect_download() as dl:page.evaluate('__act("export-html")')
 raw=Path(dl.value.path()).read_text();assert 'Texto actualizado desde la segunda hoja' in raw and 'Segundo apunte' in raw and 'data-k45-block' not in raw and '<td>Lectura inicial</td>' in raw
 import zipfile
 with page.expect_download() as doc:page.evaluate('__act("export-docx")')
 with zipfile.ZipFile(doc.value.path()) as z:
  xml=z.read('word/document.xml').decode();assert 'Texto actualizado desde la segunda hoja' in xml and 'Lectura inicial' in xml and 'Segundo apunte' in xml
 print('verified collection filters, board, checklist, cross-note sync, backlinks, HTML export. Errors:',errors);assert not errors;b.close()
