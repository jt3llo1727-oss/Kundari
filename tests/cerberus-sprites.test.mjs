import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {cerberusFrame,cerberusRect,cerberusPhase,FRAME_COUNT} from '../public/cerberus-sprites.js';
test('Cerbero: doce fotogramas y ciclo continuo',()=>{assert.equal(FRAME_COUNT,12);assert.deepEqual(Array.from({length:12},(_,i)=>cerberusFrame('walk',(i+.5)/12)),Array.from({length:12},(_,i)=>i));assert.equal(cerberusFrame('walk',1),0);assert.equal(cerberusFrame('idle',.8),0);});
test('Cerbero: fase de marcha depende de distancia absoluta',()=>{assert.ok(Math.abs(cerberusPhase(.2,0,100)-.2)<1e-9);assert.equal(cerberusPhase(0,21,100),.5);assert.equal(cerberusPhase(0,-21,100),.5);});
test('Cerbero: atlas RGBA de 12 celdas',async()=>{const p=await readFile(new URL('../public/assets/mascotas/cerbero-marcha.png',import.meta.url));assert.equal(p.readUInt32BE(16),1408);assert.equal(p.readUInt32BE(20),792);assert.equal(p[25],6);assert.deepEqual(cerberusRect(11),[1056,528,352,264]);});
test('Cerbero: integrado en selector, marcha y caché',async()=>{const read=x=>readFile(new URL('../public/'+x,import.meta.url),'utf8');const s=await read('pet-motion.js');assert.match(s,/createRealCerberus\(rigHost\)/);assert.match(s,/cerberusPhase\(phase/);const app=await read('app.js');for(const pet of ['Hurón','Cerbero','Camaleón','Mapache'])assert.ok(app.includes(`'${pet}':`));assert.match(await read('sw.js'),/cerberus-sprites.js.*cerbero-marcha.png/);});
