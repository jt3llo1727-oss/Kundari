import test from 'node:test';import assert from 'node:assert/strict';import {pageLayout,countPages,numericRange} from '../public/editor-tools.js';import {crc32,zipStored} from '../public/docx-export.js';
test('A4 y márgenes predeterminados',()=>{const l=pageLayout();assert.equal(l.width,794);assert.equal(l.contentHeight,995);assert.equal(l.margin,64)});
test('Carta horizontal y margen válido',()=>{const l=pageLayout({paper:'Carta',orientation:'landscape',margin:48});assert.equal(l.width,1056);assert.equal(l.height,816);assert.equal(l.contentWidth,960)});
test('Normaliza datos de diseño inválidos',()=>{assert.equal(pageLayout({paper:'x',margin:-500}).paper,'A4');assert.equal(pageLayout({margin:123}).margin,64);assert.equal(pageLayout(null).width,794)});
test('Número de hojas en función del ancho real fragmentado',()=>{const l=pageLayout();assert.equal(countPages(l.contentWidth,l),1);assert.equal(countPages(l.contentWidth+2*(l.width+l.gap),l),3)});
test('Control de límites numéricos',()=>{assert.equal(numericRange(200,10,100,45),100);assert.equal(numericRange('bad',10,100,45),45)});
test('CRC32 estándar',()=>assert.equal(crc32(new TextEncoder().encode('123456789')),0xcbf43926));
test('Exportador genera archivo ZIP con firma y directorio central',async()=>{const b=zipStored({'a.xml':'<a/>'});const a=new Uint8Array(await b.arrayBuffer()),v=new DataView(a.buffer);assert.equal(v.getUint32(0,true),0x04034b50);assert.equal(v.getUint32(a.length-22,true),0x06054b50);assert.equal(v.getUint16(a.length-12,true),1)});
