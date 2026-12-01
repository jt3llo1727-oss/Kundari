import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
const read=f=>readFile(new URL('../public/'+f,import.meta.url),'utf8');
test('modern toolbar keeps advanced controls and writes only profile preferences',async()=>{const s=await read('app.js');assert.match(s,/case 'k26-mode':state\.profile\.k26Mode=/);assert.match(s,/case 'tools-group'/);assert.match(s,/data-action="k26-mode"/);assert.match(s,/state\.profile\.k26Favorites=keys\.slice\(\)/);assert.match(s,/id="font-format"/);assert.match(s,/id="font-size"/);});
test('nested page cards and collections preserve safe internal link representation',async()=>{const s=await read('app.js');assert.match(s,/n\.parentId=parent\.id/);assert.match(s,/k26-collection-table/);assert.match(s,/existing\.replaceWith\(t\.content\)/);assert.match(s,/closest\('\.k16-page-card,\.k26-collection'\)/);assert.match(s,/\['cards','list','table'\]\.includes/);});
test('stable storage namespace and original identity assets are retained',async()=>{assert.equal((await import('../public/scope569.js')).databaseName569('local'),'kundari-local-v1');assert.match(await read('storage.js'),/indexedDB.open\(databaseName569\(\),1\)/);assert.match(await read('sw.js'),/kundari-0\.57.*assets\/kairumi-cerbero\.svg/);assert.match(await read('pet-motion.js'),/root\.dataset\.mood/);});
