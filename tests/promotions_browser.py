"""Real local server, actual accounts and Chromium; no external service required."""
import os,subprocess,tempfile,time,socket
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as data:
    with socket.socket() as s:
        s.bind(('127.0.0.1',0));port=s.getsockname()[1]
    key='test-local-admin-unique-secret-not-for-production'
    server=subprocess.Popen(['node','server.mjs'],cwd=root,env={**os.environ,'PORT':str(port),'KUNDARI_DATA_DIR':data,'KUNDARI_ADMIN_TOKEN':key},stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    try:
        print(server.stdout.readline().decode().strip(),flush=True)
        with sync_playwright() as p:
            b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);q=b.new_page(viewport={'width':1280,'height':960});errors=[];q.on('pageerror',lambda e:errors.append(str(e)))
            q.goto(f'http://127.0.0.1:{port}/',wait_until='domcontentloaded');q.locator('[data-action=onboard-finish]').click();q.locator('[data-id=billing][data-action=go]').first.click();q.locator('[data-action=promo-open]').click();q.locator('[data-promo-account]').click();q.locator('#account-email').fill('owner@example.test');q.locator('#account-password').fill('test-password-12345');q.locator('#account-form [value=register]').click();q.locator('[data-account=logout]').wait_for();q.locator('#modal [data-action=close]').click();q.locator('[data-action=promo-open]').click();q.locator('[data-promo-view=admin]').click();q.locator('[name=key]').fill(key);q.locator('[data-promo-form=unlock] button').click();q.locator('[data-promo-form=create] [name=email]').fill('guest@example.test');q.locator('[name=plan]').select_option('year');q.locator('[data-promo-form=create] button[type=submit]').click();code=q.locator('[aria-label="Código generado"]').input_value();assert code.startswith('KD-');q.screenshot(path='/mnt/data/Kundari-v0.28.6-promociones.png');q.locator('[data-promo-account]').click();q.locator('[data-account=logout]').click();q.locator('#account-email').fill('guest@example.test');q.locator('#account-password').fill('test-password-12345');q.locator('#account-form [value=register]').click();q.locator('[data-account=logout]').wait_for();q.locator('#modal [data-action=close]').click();q.locator('[data-action=promo-open]').click();q.locator('[name=code]').fill(code);q.locator('[data-promo-form=redeem] button').click();q.locator('#kp-user .kp-code-row').wait_for();assert 'Activo' in q.locator('#kp-user .kp-code-row').inner_text();q.locator('[name=code]').fill(code);q.locator('[data-promo-form=redeem] button').click();q.wait_for_function("document.querySelector('#kp-status').textContent.includes('no disponible')");assert not errors,errors;print('PASS: registro, administración, creación, canje y rechazo del segundo uso en Chromium con servidor real.',flush=True);b.close()
    finally:
        server.terminate();server.wait(timeout=5)
