"""Prueba opcional: servidor activo, Playwright y Chromium disponibles."""
from playwright.sync_api import sync_playwright, expect
import os
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
    page=b.new_page(viewport={'width':1200,'height':800}); errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(os.environ.get('KUNDARI_URL','http://127.0.0.1:4173/'))
    page.get_by_role('button',name='Continuar').click();page.get_by_role('button',name='Continuar').click();page.get_by_role('button',name='Entrar a Kundari').click()
    page.locator('.sidebar [data-id="settings"]').click()
    expect(page.locator('#pet-name')).to_have_value('Kiremi');expect(page.locator('[data-action="pet-terry"]')).to_have_count(0)
    pet=page.locator('#kiremi-companion');expect(pet.locator('.kiremi-pause')).to_have_count(0)
    page.locator('.sidebar [data-id="home"]').click();expect(pet).to_be_visible();expect(pet.locator('.ferret-sprite')).to_be_visible();expect(pet.locator('.kiremi-body')).to_have_css('animation-name','none')
    sprite=pet.locator('.ferret-sprite');d=sprite.get_attribute('data-frame');page.wait_for_timeout(350);assert d!=sprite.get_attribute('data-frame')
    page.locator('.sidebar [data-id="settings"]').click();page.locator('#pet-name').fill('Mi hurón');page.locator('[data-petpref="movement"]').uncheck();page.locator('.sidebar [data-id="home"]').click();x=pet.bounding_box()['x'];page.wait_for_timeout(600);assert abs(pet.bounding_box()['x']-x)<1
    page.reload();page.locator('.sidebar [data-id="settings"]').click();expect(page.locator('#pet-name')).to_have_value('Mi hurón');expect(page.locator('[data-petpref="movement"]')).not_to_be_checked()
    assert not errors,errors
    b.close()
