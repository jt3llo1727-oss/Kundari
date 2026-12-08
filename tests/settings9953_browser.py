from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('KUNDARI_CHROMIUM') or p.chromium.executable_path,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1440,'height':900})
 page.on('pageerror',lambda e: print('PAGEERROR',e,flush=True))
 page.goto('http://127.0.0.1:4188/')
 page.wait_for_timeout(2000)
 print(page.locator('body').inner_text()[:1800],flush=True)
 for sel in ['#k900-first button','.ki-entry-card [data-action=identity-local]','[data-action=onboard-finish]','.k538-tour [data-tour=done]','.k538-tour [data-tour=pause]']:
  loc=page.locator(sel).first
  if loc.is_visible():
   loc.click(timeout=3000);page.wait_for_timeout(350)
 print('AFTER',page.locator('body').inner_text()[:1400],flush=True)
 page.get_by_text('Cuenta y ayuda',exact=True).click();page.wait_for_timeout(300)
 print('NAV',page.locator('[data-id=settings]:visible').count(),flush=True)
 if page.locator('[data-id=settings]:visible').count():
  page.locator('[data-id=settings]:visible').first.click(timeout=2000);page.wait_for_timeout(500)
 print('SETTINGS',page.locator('.k53-settings').count(),flush=True)
 assert page.locator('.k53-settings').count()==1
 Path('artifacts/settings9953').mkdir(parents=True,exist_ok=True)
 # Real app and local Free session: every settings panel is reachable.
 for link in page.locator('.k53-settings nav a').all():
  id=link.get_attribute('href');link.click();page.wait_for_timeout(150);assert page.locator(id).is_visible(),id
 page.locator('.k53-settings nav a[href="#k287-billing"]').click()
 page.locator('[data-k21-member=soles]:visible').click();assert page.locator('[data-k21-member-page=soles]').is_visible()
 page.locator('[data-soles9953="250"]').click();assert page.locator('[data-soles-quantity9953]').input_value()=='250'
 page.locator('[data-k21-member-page=soles] [data-k21-member=home]').click()
 page.locator('.k53-settings nav a[href="#ki-appearance"]').click();page.locator('[data-section=themes]').click();page.wait_for_timeout(900)
 frame=page.locator('[data-preview-frame]');assert frame.evaluate('(e)=>e.dataset.ready')=='1'
 read='()=>[document.body.className,document.body.getAttribute("style")]'
 before=page.evaluate(read); beforeframe=frame.evaluate('(e)=>e.contentDocument.body.getAttribute("style")')
 page.locator('[data-choice=appearanceMode530][data-value=dark]').click();page.wait_for_timeout(400)
 print('PREVIEW_ISOLATED',before==page.evaluate(read),beforeframe!=frame.evaluate('(e)=>e.contentDocument.body.getAttribute("style")'),flush=True)
 assert before==page.evaluate(read),'draft altered live body'
 assert beforeframe!=frame.evaluate('(e)=>e.contentDocument.body.getAttribute("style")'),'preview did not update'
 print('FOOTER',page.locator('.k52-footer').bounding_box(),flush=True)
 page.locator('[data-studio=apply]').click();page.wait_for_timeout(500)
 print('MODE_AFTER_APPLY',page.evaluate(read)==before,'status',page.locator('[data-status]').first.inner_text() if page.locator('[data-status]').count() else '-',flush=True)
 assert page.evaluate(read)!=before,'Free mode change did not apply'
 if not page.locator('[data-section=themes]').is_visible():
  page.locator('[data-section=""]').first.click()
 page.locator('[data-section=bars]').click();page.locator('[data-section=dock]').click();page.wait_for_timeout(600)
 print('DOCK',page.locator('[data-choice]').evaluate_all('(els)=>els.map(e=>[e.dataset.choice,e.dataset.value])'),flush=True)
 page.locator('[data-choice="appearance9952.dock.style"][data-value="floating"]').click();page.wait_for_timeout(200)
 before=page.evaluate(read);page.locator('[data-studio=apply]').click();page.wait_for_timeout(200)
 assert before==page.evaluate(read),'Free advanced appearance was applied'
 print('FREE_GUARD',page.locator('[data-status]').inner_text(),flush=True)
 page.locator('[data-preview-device]').select_option('iphone');page.wait_for_timeout(800)
 for w,h in [(1440,900),(834,1194),(390,844),(320,700)]:
  page.set_viewport_size({'width':w,'height':h});page.wait_for_timeout(180)
  assert page.evaluate('document.documentElement.scrollWidth')<=w, 'horizontal overflow at '+str(w)
  page.screenshot(path='artifacts/settings9953/dock-'+str(w)+'.png')
 print('PASS: settings, isolated preview, membership, Free permissions and responsive sizes',flush=True)
 b.close()
