"""Optional end-to-end smoke check. Run with server active, Python + Playwright + Chromium installed."""
from playwright.sync_api import sync_playwright
import os
from pathlib import Path
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    ctx=browser.new_context(viewport={'width':1365,'height':940},accept_downloads=True)
    page=ctx.new_page(); errors=[]; page.on('pageerror',lambda err: errors.append(str(err)))
    page.on('dialog',lambda d:d.accept())
    page.goto(os.environ.get('KUNDARI_URL','http://127.0.0.1:4173'))
    page.locator('#profile-name').fill('Estudiante demo')
    page.get_by_role('button',name='Continuar').click(); page.get_by_role('button',name='Continuar').click()
    page.locator('[data-action="choose-pet"][data-id="Cerbero"]').click();page.get_by_role('button',name='Entrar a Kundari').click()
    page.get_by_role('button',name='Nueva nota',exact=True).click();page.locator('#note-title').fill('Anatomía')
    page.locator('#editor').fill('La neurona transmite señales. La sinapsis permite la comunicación.')
    page.locator('#editor').focus();page.keyboard.press('Control+a');page.locator('[data-cmd="bold"]').click();assert '<b>' in page.locator('#editor').inner_html() or '<strong>' in page.locator('#editor').inner_html()
    page.get_by_role('button',name='Extraer ideas principales').click();assert 'La neurona' in page.locator('#outline-result').inner_text()
    page.get_by_role('button',name='Crear tarjeta de estudio').click();page.locator('[name="front"]').fill('¿Qué transmite señales?');page.locator('[name="back"]').fill('La neurona');page.get_by_role('button',name='Guardar',exact=True).click()
    page.get_by_role('button',name='Crear pendiente').click();page.get_by_role('button',name='Guardar',exact=True).click()
    page.locator('[data-action="go"][data-id="notes"]').first.click();page.get_by_role('button',name='+ Carpeta').click();page.locator('[name="name"]').fill('Neuro');page.get_by_role('button',name='Guardar',exact=True).click();page.locator('#search-notes').fill('Anatomía');assert page.locator('#note-results .note-card').count()==1
    page.locator('#note-results .note-card').click();page.locator('#note-folder').select_option(label='Neuro');page.locator('#note-mode').select_option('paged');assert 'paged' in page.locator('#editor').get_attribute('class')
    page.get_by_role('button',name='Exportar',exact=True).click();
    with page.expect_download() as d: page.get_by_role('button',name='Documento HTML (con formato)').click()
    assert d.value.suggested_filename=='Anatomía.html';page.get_by_role('button',name='Cerrar',exact=True).click()
    page.locator('[data-action="go"][data-id="study"]').first.click();page.get_by_role('button',name='Estudio clásico').click();page.get_by_role('button',name='Mostrar respuesta').click();assert 'La neurona' in page.locator('.flash').inner_text();page.get_by_role('button',name='Sí la sabía').click();assert 'Estás al corriente' in page.locator('.main').inner_text()
    page.locator('[data-action="go"][data-id="library"]').first.click();
    with page.expect_file_chooser() as fc: page.get_by_role('button',name='+ Importar archivos').click()
    fc.value.set_files({'name':'prueba.txt','mimeType':'text/plain','buffer':b'contenido de prueba'});page.get_by_text('prueba.txt',exact=True).wait_for()
    page.locator('[data-action="go"][data-id="agenda"]').first.click();page.locator('[data-task]').first.check();assert page.locator('[data-task]').first.is_checked()
    page.locator('[data-action="go"][data-id="settings"]').first.click();
    with page.expect_download() as d: page.get_by_role('button',name='Exportar copia de seguridad').click()
    backup=d.value.path();assert 'respaldo.json' in d.value.suggested_filename
    page.reload();page.locator('h1').wait_for();assert 'Estudiante demo' in page.locator('h1').inner_text();assert 'Anatomía' in page.locator('.main').inner_text()
    page.locator('[data-action="go"][data-id="settings"]').first.click();
    with page.expect_file_chooser() as fc: page.get_by_role('button',name='Restaurar copia de seguridad').click()
    fc.value.set_files(str(backup));page.get_by_text('Respaldo restaurado',exact=True).wait_for();assert 'Anatomía' in page.locator('.main').inner_text()
    page.screenshot(path=os.environ.get('KUNDARI_SCREENSHOT','/tmp/kundari-home.png'),full_page=True)
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path='/tmp/kundari-mobile.png',full_page=True)
    assert not errors,errors
    print('PASS: bienvenida, mascota, editor, formato, carpeta, búsqueda, exportación HTML, tarjetas, agenda, biblioteca, respaldo y restauración, persistencia; sin errores JS.')
    browser.close()
