"""End-to-end: real HTTP server + Chromium + IndexedDB; temporary server data."""
from playwright.sync_api import sync_playwright
import os, tempfile, subprocess, time, urllib.request, socket
from pathlib import Path
root=Path(__file__).resolve().parents[1]
with socket.socket() as sock:
    sock.bind(('127.0.0.1',0)); port=sock.getsockname()[1]
base=f'http://127.0.0.1:{port}'
with tempfile.TemporaryDirectory() as data:
    server=subprocess.Popen(['node','server.mjs'],cwd=root,env={**os.environ,'PORT':str(port),'HOST':'127.0.0.1','KUNDARI_DATA_DIR':data,'KUNDARI_PUBLIC_ORIGIN':''},stdout=subprocess.DEVNULL)
    try:
        for i in range(40):
            try: urllib.request.urlopen(base,timeout=1); break
            except OSError: time.sleep(.1)
        with sync_playwright() as p:
            browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
            a=browser.new_context(viewport={'width':1440,'height':1000}); b=browser.new_context(viewport={'width':1440,'height':1000})
            errors=[]
            def setup(ctx):
                page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.on('dialog',lambda d:d.accept());page.goto(base);page.get_by_role('button',name='Omitir recorrido',exact=True).click();page.locator('[data-action=go][data-id=settings]').first.click();page.get_by_role('button',name='Abrir cuenta y sincronización').click();page.locator('#account-email').wait_for();page.locator('#account-email').fill('piloto@example.test');page.locator('#account-password').fill('demo-password-123456');return page
            x=setup(a);x.get_by_role('button',name='Crear cuenta',exact=True).click();x.get_by_text('Sesión iniciada',exact=True).wait_for();x.get_by_role('button',name='Cerrar',exact=True).click();x.locator('[data-action=go][data-id=notes]').first.click();x.get_by_role('button',name='Nueva nota',exact=True).click();x.locator('#note-title').fill('Apunte sincronizado');x.locator('#editor').fill('Contenido de prueba privado');x.locator('[data-action=go][data-id=settings]').first.click();x.get_by_role('button',name='Abrir cuenta y sincronización').click();x.get_by_role('button',name='Enviar copia local').click();x.get_by_text('Copia guardada en el servidor.',exact=True).wait_for();x.screenshot(path=os.environ.get('KUNDARI_SCREENSHOT','/tmp/kundari-account.png'))
            y=setup(b);y.get_by_role('button',name='Iniciar sesión',exact=True).click();y.get_by_role('button',name='Recuperar copia').click();y.get_by_text('Respaldo restaurado',exact=True).wait_for();y.locator('[data-action=go][data-id=notes]').first.click();y.get_by_text('Apunte sincronizado',exact=True).wait_for();y.reload();y.locator('[data-action=go][data-id=notes]').first.click();y.get_by_text('Apunte sincronizado',exact=True).wait_for();assert not errors,errors;print('PASS: cuentas, copia entre dos perfiles, restauración y persistencia IndexedDB.')
            browser.close()
    finally:
        server.terminate();server.wait(timeout=5)
