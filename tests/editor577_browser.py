"""Exercise the actual served app, with disposable storage. Requires Chromium + Playwright."""
import os, tempfile, subprocess, time, urllib.request, socket
from playwright.sync_api import sync_playwright
sock=socket.socket();sock.bind(('127.0.0.1',0));port=sock.getsockname()[1];sock.close();base=f'http://127.0.0.1:{port}'
with tempfile.TemporaryDirectory() as d:
 env=dict(os.environ,PORT=str(port),HOST='127.0.0.1',KUNDARI_DATA_DIR=d)
 server=subprocess.Popen(['node','server.mjs'],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 try:
  for _ in range(50):
   try:
    if urllib.request.urlopen(base+'/release.json',timeout=1).status==200:break
   except Exception:time.sleep(.1)
  else:raise RuntimeError('Server unavailable')
  with sync_playwright() as p:
   b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':1440,'height':900},service_workers='block');page.set_default_timeout(7000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   page.goto(base+'/',wait_until='domcontentloaded');page.locator('[data-action=identity-local]').click();page.locator('[data-action=onboard-finish]').click();page.wait_for_timeout(500)
   # Start through the real UI; title must transfer focus to actual editable paragraph.
   page.locator('[data-action=new-note]:visible').first.click();title=page.locator('#note-title');title.fill('Prueba cursor 577');title.press('Enter')
   page.wait_for_timeout(200)
   assert page.evaluate("document.activeElement.id==='editor' && getSelection().isCollapsed && document.querySelector('#editor').contains(getSelection().anchorNode)"), page.evaluate("[document.activeElement.id,getSelection().anchorNode?.nodeName]")
   page.keyboard.type('Texto escrito sin clic');assert 'Texto escrito sin clic' in page.locator('#editor').inner_text();assert title.input_value()=='Prueba cursor 577'
   # Both full-size and narrow screens: measure actual rendered elements and captions.
   page.locator('[data-action=k533-tab][data-id=insert]:visible').click()
   for w in [1440,1024,768,390]:
    page.set_viewport_size({'width':w,'height':900});page.wait_for_timeout(200)
    result=page.evaluate('''()=>{const bar=document.querySelector('.k282-insert-strip');const bs=[...bar.querySelectorAll(':scope > button')].filter(e=>e.getClientRects().length);const rect=e=>e.getBoundingClientRect();const collisions=[];for(let i=0;i<bs.length;i++)for(let j=i+1;j<bs.length;j++){let a=rect(bs[i]),b=rect(bs[j]);if(Math.min(a.right,b.right)-Math.max(a.left,b.left)>1&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>1)collisions.push([bs[i].title,bs[j].title]);}const labels=bs.flatMap(b=>[...b.querySelectorAll(':scope > span')].filter(s=>s.getClientRects().length).map(s=>({name:b.title,inside:rect(s).left>=rect(b).left-1&&rect(s).right<=rect(b).right+1})));return {count:bs.length,collisions,labels}}''')
    print(w,result,flush=True);assert result['count']==13 and not result['collisions'] and all(x['inside'] for x in result['labels']),result
   print('PASS: actual editor title → body → keyboard typing; insertion toolbar at 4 viewport widths',flush=True);b.close()
 finally:server.terminate();server.wait(5)
