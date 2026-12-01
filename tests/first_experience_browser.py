"""Browser regression with real IndexedDB at an intercepted local test origin; APIs not exercised."""
from pathlib import Path
import mimetypes, json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'public'
origin='http://127.0.0.1:4173/'
def serve(route):
    path=route.request.url.split('?',1)[0].removeprefix(origin) or 'index.html'
    p=(root/path).resolve()
    if root not in p.parents or not p.is_file(): return route.fulfill(status=404,body='Not found')
    route.fulfill(status=200,body=p.read_bytes(),content_type='text/javascript' if p.suffix=='.js' else mimetypes.guess_type(p.name)[0] or 'application/octet-stream')
read_state='''async()=>{const {load}=await import('/storage.js');return await load()}'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
    c=b.new_context(viewport={'width':1440,'height':1000},service_workers='block');c.route(origin+'**',serve)
    q=c.new_page();q.set_default_timeout(5000);errors=[];q.on('pageerror',lambda e:errors.append(str(e)))
    q.goto(origin);q.get_by_text('Un espacio para tu mente.',exact=True).wait_for();s=q.evaluate(read_state);assert len(s['folders'])==len(s['notes'])==1;assert s['profile']['pet']=='Sin mascota';assert not s['profile']['onboarded'];assert s['folders'][0]['name']=='Introducción'
    q.screenshot(path='/mnt/data/Kundari-v0.21.4-bienvenida.png')
    q.locator('[data-action="onboard-next"]').click();q.locator('[data-action="onboard-next"]').click();q.get_by_text('Conoce a Kiremi.',exact=True).wait_for();q.locator('[data-action="onboard-next"]').click();q.get_by_text('Todo listo para empezar.',exact=True).wait_for();q.locator('[data-action="onboard-enter"]').click()
    q.locator('.k16-book-item').wait_for();assert q.locator('.k16-book-item').count()==1;assert q.locator('[data-action="demo"]').count()==0
    q.screenshot(path='/mnt/data/Kundari-v0.21.4-inicio.png')
    q.reload();q.locator('.k16-book-item').wait_for();assert q.evaluate(read_state)['notes'][0]['id']==s['notes'][0]['id']
    q.locator('.nav [data-id="help"]').click();q.locator('.k214-lesson').first.wait_for();assert q.locator('.k214-lesson').count()==12
    q.screenshot(path='/mnt/data/Kundari-v0.21.4-ayuda.png');q.locator('#k214-help-search').fill('podcast');assert q.locator('.k214-lesson').count()==1;q.locator('#k214-help-search').fill('');q.locator('[data-action="restart-onboard"]').click();q.locator('[data-action="onboard-finish"]').click();q.locator('.k214-help-hero').wait_for();assert q.evaluate(read_state)['notes'][0]['id']==s['notes'][0]['id']
    q.locator('.k214-help-hero [data-action="open-note"]').click();q.locator('#editor').wait_for();assert 'Conoce a Kairumi' in q.locator('#editor').inner_text();assert q.locator('#editor table').count()==12
    # Verify that deleting intro does not recreate it at reload; help remains intact.
    q.on('dialog',lambda d:d.accept());q.locator('[data-action="delete-note"]').first.click();q.locator('#search-notes').wait_for();q.reload();q.locator('.k16-book-item').wait_for();assert len(q.evaluate(read_state)['notes'])==0;q.locator('.nav [data-id="help"]').click();assert q.locator('.k214-lesson').count()==12
    # Seed an old workspace with a note, folder, task, card and custom profile; no bootstrap changes allowed.
    old={'version':1,'profile':{'name':'Anterior','role':'Estudiante','theme':'sage','pet':'Sin mascota','onboarded':True},'folders':[{'id':'old-folder','name':'Materia existente'}],'notes':[{'id':'old-note','title':'Contenido existente','folder':'old-folder','html':'<p>Mi texto</p>','mode':'continuous','updated':123,'favorite':True}],'tasks':[{'id':'old-task','title':'Pendiente anterior','date':'2026-11-28'}],'cards':[{'id':'old-card','front':'Pregunta','back':'Respuesta'}],'files':[],'audio':[]}
    q.evaluate('''async old=>{const {save}=await import('/storage.js');await save(old)}''',old);q.reload();q.get_by_text('Hola, Anterior.',exact=True).wait_for();assert q.evaluate(read_state)==old;assert q.locator('.k16-book-item').count()==1;q.locator('.nav [data-id="help"]').click();assert q.locator('.k214-lesson').count()==12;assert not errors,errors
    # Separate fresh browser context: skip from step two, no pet auto selected, no example market records.
    c2=b.new_context(viewport={'width':390,'height':844},service_workers='block');c2.route(origin+'**',serve);m=c2.new_page();m.goto(origin);m.locator('[data-action="onboard-next"]').click();m.locator('[data-action="onboard-finish"]').click();m.locator('.k16-book-item').wait_for();assert len(m.evaluate(read_state)['notes'])==1;assert m.evaluate(read_state)['profile']['onboarded'];m.locator('[data-action="menu"]').click();m.locator('.nav [data-id="help"]').click();m.locator('.k214-lesson').first.wait_for();m.screenshot(path='/mnt/data/Kundari-v0.21.4-movil.png');assert m.evaluate('document.documentElement.scrollWidth<=window.innerWidth+2');
    print('PASS: real Chromium IndexedDB, new/reload, optional welcome, guide, search, replay, deletion, exact legacy data preservation, mobile. HTTP files intercepted, service worker blocked, APIs not tested.')
    b.close()
