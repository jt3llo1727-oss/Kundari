"""Browser-level account recovery test using actual app/IndexedDB and a simulated cloud, no production credentials."""
from pathlib import Path
import json, subprocess, mimetypes
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]; public=root/'public'
fixtures=json.loads(subprocess.check_output(['node','--input-type=module','-e', '''import {freshWorkspace} from './public/first-experience.js';import {initial,makeNote,uid} from './public/model.js';import {sealBackup} from './public/reliability33.js';const local=freshWorkspace(initial,makeNote,uid);local.profile.onboarded=true;const remote=structuredClone(local);remote.profile.theme='custom';remote.profile.personalTheme={accent:'#329b9e'};for(let i=0;i<4;i++)remote.notes.push(makeNote('Prueba '+i));const conflict=structuredClone(local);conflict.notes[0].html+='<p>Mi nota personal</p>';console.log(JSON.stringify({local,remote:await sealBackup({state:remote,blobs:{}}),conflict}));'''],cwd=root,text=True))
base='http://127.0.0.1:4173';account={'email':'test@example.test'};revision='d'*64
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 for kind in ['local','conflict']:
  context=browser.new_context(viewport={'width':390,'height':844},service_workers='block');page=context.new_page();errors=[];puts=[];page.on('pageerror',lambda e:errors.append(str(e)))
  def route(r):
   path=urlparse(r.request.url).path
   if path=='/seed':return r.fulfill(body='<html>seed</html>',content_type='text/html')
   if path=='/api/account/status':return r.fulfill(json={'account':account,'accountLabel':'test','maxBytes':1048576,'mode':'https-proxy','sessionDiagnostic':{'release':'0.57.10'}})
   if path=='/api/account/snapshot/meta':return r.fulfill(json={'revision':revision,'digest':fixtures['remote']['integrity33']['digest'],'integrity':'verified','summary':{'notes':5,'folders':0,'tasks':0,'cards':0,'files':0,'audio':0,'trash':0},'updated':1700000000000})
   if path=='/api/account/snapshot':
    if r.request.method=='PUT':puts.append(r.request.post_data);return r.fulfill(status=409,json={'error':'test must not push'})
    return r.fulfill(json={'revision':revision,'backup':fixtures['remote']})
   if path=='/api/account/snapshot/history':return r.fulfill(json={'revisions':[]})
   if path.startswith('/api/'):return r.fulfill(status=404,json={'error':'offline test'})
   f=public/('index.html' if path=='/' else path.lstrip('/'))
   if path=='/app.js':return r.fulfill(body=f.read_text().replace("location.protocol==='https:'&&/\\.onrender\\.com$/.test(location.hostname)","location.hostname==='127.0.0.1'"),content_type='text/javascript')
   if f.is_file():return r.fulfill(path=str(f),content_type=mimetypes.guess_type(str(f))[0] or 'application/octet-stream')
   return r.fulfill(status=404,body='')
  page.route(base+'/**',route);page.goto(base+'/seed');page.evaluate('''async data=>{await new Promise((ok,no)=>{const r=indexedDB.open('kundari-local-v1:account:'+encodeURIComponent('test@example.test'),1);r.onupgradeneeded=()=>{r.result.createObjectStore('data');r.result.createObjectStore('blobs');};r.onerror=()=>no(r.error);r.onsuccess=()=>{const db=r.result,t=db.transaction('data','readwrite');t.objectStore('data').put(data,'state');t.oncomplete=()=>{db.close();ok()};t.onabort=()=>no(t.error);};})}''',fixtures[kind]);page.goto(base+'/',wait_until='domcontentloaded');page.wait_for_selector('.bottom-nav',state='attached',timeout=15000);page.wait_for_timeout(1200)
  result=page.evaluate('''async()=>{const db=await new Promise((ok,no)=>{const r=indexedDB.open('kundari-local-v1:account:'+encodeURIComponent('test@example.test'),1);r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error)});const t=db.transaction('data','readonly'),store=t.objectStore('data');const get=k=>new Promise(ok=>{const r=store.get(k);r.onsuccess=()=>ok(r.result)});const [s,rescue]=await Promise.all([get('state'),get('cloud-rescue578')]);db.close();return {count:s.notes.length,theme:s.profile.theme,personalTheme:s.profile.personalTheme,rescue:rescue?.state?.notes?.length||0,nav:[...document.querySelectorAll('.bottom-nav>button')].map(x=>x.dataset.id),more:!!document.querySelector('.mobilebar [data-action=k539-more]'),toggle:!!document.querySelector('.bottom-nav .k576-library-toggle')}}''')
  print(kind,result,'errors',errors,'puts',len(puts),flush=True)
  assert not errors,errors;assert not puts,puts
  if kind=='local':
   assert result['count']==5 and result['theme']=='custom' and result['rescue']==1,result
   assert result['nav']==['home','spaces','kairumi','study','agenda'] and result['more'] and not result['toggle'],result
  else:assert result['count']==1 and result['theme']=='burgundy' and result['rescue']==0,result
  context.close()
 browser.close()
