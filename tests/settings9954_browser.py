from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('KUNDARI_CHROMIUM') or p.chromium.executable_path,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1440,'height':900})
 errors=[]
 page.on('pageerror',lambda e: errors.append(str(e)))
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
 # Visual acceptance: only the four requested sections, desktop, tablet and phone.
 out=Path('artifacts/settings9954');out.mkdir(parents=True,exist_ok=True)
 for w,h in [(1440,900),(834,1194),(390,844),(320,700)]:
  page.set_viewport_size({'width':1440,'height':900});page.wait_for_timeout(200)
  for section in ['k287-profile','k287-billing','k287-referrals','ki-appearance']:
   page.set_viewport_size({'width':1440,'height':900});page.wait_for_timeout(150)
   page.locator('.k53-settings nav a[href="#'+section+'"]').click();page.wait_for_timeout(200)
   page.set_viewport_size({'width':w,'height':h});page.wait_for_timeout(250)
   assert page.locator('#'+section).is_visible(),section
   assert page.locator('.k53-settings > .panel:visible').count()==1,(section,w)
   if section=='ki-appearance':
    assert page.locator('.k54-category-copy strong:visible').count()==9,w
   assert page.evaluate('document.documentElement.scrollWidth')<=w,(section,w)
   page.screenshot(path=str(out/(section+'-'+str(w)+'.png')),full_page=True)
   print('PASS',section,w,flush=True)
 page.set_viewport_size({'width':1440,'height':900});page.wait_for_timeout(200)
 page.locator('.k53-settings nav a[href="#k287-billing"]').click();page.locator('[data-k21-member=gift]').click();assert page.locator('[data-k21-member-page=gift]').is_visible();assert page.locator('input[name=k54gift]').count()==2
 page.locator('[data-k21-member-page=gift] input[value=pro]').check();assert page.locator('[data-k21-member-page=gift] input[value=pro]').is_checked();page.screenshot(path=str(out/'gift.png'))
 page.locator('[data-k21-member-page=gift] [data-k21-member=home]').click()
 page.locator('.k53-settings nav a[href="#ki-appearance"]').click();assert page.locator('.k54-category-art').count()==9
 assert page.locator('.k54-category-copy:visible').count()==9
 assert page.locator('.k54-category-copy strong:visible').count()==9
 print('PASS: four sections, responsive sizes and gift selector',flush=True)
 page.set_viewport_size({'width':1440,'height':900})
 page.locator('.k53-settings nav a[href="#k287-billing"]').click()
 page.locator('[data-k21-member="plans"]').first.click()
 page.set_viewport_size({'width':390,'height':844})
 page.wait_for_timeout(200)
 grid=page.locator('.k22-plan-grid')
 assert grid.locator('.k22-plan-card').count()==3
 assert grid.evaluate('(e)=>e.scrollWidth<=e.clientWidth+1')
 assert page.evaluate('document.documentElement.scrollWidth')<=390
 page.screenshot(path=str(out/'plans-390.png'),full_page=True)
 page.locator('[data-k21-member-page="plans"] [data-k21-member="home"]').click()
 page.locator('[data-k21-member="soles"]').click()
 assert page.locator('[data-soles9953]').count()==6
 page.locator('[data-soles9953="2500"]').click()
 assert page.locator('[data-soles-quantity9953]').input_value()=='2500'
 page.screenshot(path=str(out/'soles-390.png'),full_page=True)
 print('PASS: mobile plan comparison and six Soles packs',flush=True)
 assert not errors,errors
 b.close()
