import test from 'node:test';import assert from 'node:assert/strict';import {appearance,creativeItems,creativeBlock,stickerNames,stickerPaths,creativeTemplates,creativeClasses} from '../public/creative.js';
test('apariencia válida e independiente de nota',()=>assert.deepEqual(appearance({paper:'dots',zoom:80,accent:'#365b83'}),{paper:'dots',zoom:80,accent:'#365b83'}));
test('apariencia inválida se normaliza',()=>assert.deepEqual(appearance({paper:'url(x)',zoom:999,accent:'red;'}),appearance()));
test('13 bloques con contenido y retorno editable',()=>{assert.equal(creativeItems.length,13);for(const [id] of creativeItems)assert.match(creativeBlock(id),/<p><br><\/p>$/);assert.equal(creativeBlock('invalid'),'');});
test('columnas de uno, dos y tres',()=>{for(const [id,n] of [['columns1',1],['columns',2],['columns3',3]])assert.equal((creativeBlock(id).match(/class="note-column"/g)||[]).length,n);});
test('stickers y plantillas locales',()=>{assert.equal(stickerNames.length,stickerPaths.length);assert.equal(creativeTemplates.length,4);assert.ok(creativeClasses.includes('note-cols-3'));});
