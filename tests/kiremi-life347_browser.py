"""Isolated Chromium: real renderer and assets, no navigation or storage migration."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import base64,sys
root=Path(__file__).resolve().parents[1]/'public'
assets={str(f.relative_to(root)):'data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode() for f in (root/'assets/mascotas').glob('life-*.png')}
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':1000,'height':750});page.set_default_timeout(5000)
    page.set_content('<main style="max-width:880px;margin:auto;padding:20px"><h1>Kiremi Life</h1><div id="stage" style="display:grid;grid-template-columns:1fr 1fr;gap:15px"></div></main>');page.add_style_tag(content=(root/'styles.css').read_text());errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.evaluate('''({src,assets})=>{const prop=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{...prop,set(v){prop.set.call(this,assets[v]||v)}});const url=URL.createObjectURL(new Blob([src],{type:'text/javascript'}));import(url).then(m=>{window.life=m;window.rigs=[];for(const pet of Object.keys(m.LIFE_PETS)){const panel=document.createElement('section');panel.className='panel';panel.style.padding='14px';panel.style.minHeight='245px';const h=document.createElement('h2');h.textContent=pet;const host=document.createElement('div');host.style.cssText='height:190px;display:flex;align-items:center;justify-content:center';panel.append(h,host);document.querySelector('#stage').append(panel);window.rigs.push(m.createLifePet(host,pet,()=>{const e=document.createElement('span');e.textContent='Clásico';host.append(e);return {update(){}}}));}})}''',{'src':(root/'kiremi-life347.js').read_text(),'assets':assets})
    page.wait_for_function('document.querySelectorAll(".life347-sprite[data-frame]").length===4')
    assert page.locator('.life347-sprite:visible').count()==4
    page.evaluate('window.rigs.forEach(r=>r.update("walk",.5,0))');assert page.locator('.life347-sprite[data-frame="6"]').count()==4
    if len(sys.argv)>1:page.screenshot(path=sys.argv[1])
    page.evaluate('window.rigs.forEach(r=>r.update("idle",.9,0))');assert page.locator('.life347-sprite[data-frame="0"]').count()==4
    assert not errors,errors;browser.close();print('PASS: all four actual atlases loaded, walk frame changed, idle returned to first frame; isolated Chromium')
