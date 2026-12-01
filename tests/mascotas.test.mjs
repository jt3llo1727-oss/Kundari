import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
const read=(p)=>readFile(new URL('../public/'+p,import.meta.url));
for(const pet of ['huron','cerbero','camaleon','mapache'])test(`PNG transparente y caché: ${pet}`,async()=>{const p=await read(`assets/mascotas/${pet}.png`);assert.equal(p.subarray(1,4).toString(),'PNG');assert.equal(p[25],6);assert.equal(p.readUInt32BE(16),450);assert.equal(p.readUInt32BE(20),450);assert.ok((await read('sw.js')).toString().includes(`assets/mascotas/${pet}.png`));});
test('conserva esquema y origen de datos',async()=>{assert.equal((await import('../public/scope569.js')).databaseName569('local'),'kundari-local-v1');assert.ok((await read('storage.js')).toString().includes("indexedDB.open(databaseName569(),1)"));assert.ok((await read('app.js')).toString().includes("id==='Sin mascota'"));});
