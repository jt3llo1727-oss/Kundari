import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {defaultPaperGuide,guidePixels} from '../public/creative.js';
const read=f=>readFile(new URL('../public/'+f,import.meta.url),'utf8');
test('standard paper dimensions remain independent of miniature preview',()=>{for(const kind of ['grid','dots']){const g=defaultPaperGuide(kind);assert.equal(g.width,5);assert.equal(g.height,5);assert.ok(Math.abs(guidePixels(g).x-5*96/25.4)<.01);}assert.equal(defaultPaperGuide('lined').height,7.4);});
test('single floating assistant access; existing chat actions remain available',async()=>{const a=await read('app.js');assert.doesNotMatch(a,/k216-top-ai/);assert.match(a,/k216Launcher.id='k216-launcher'/);assert.match(a,/case 'k216-toggle':k216Toggle/);});
test('tutorial captures are present and cached',async()=>{const a=await read('app.js'),sw=await read('sw.js');for(const name of ['cover','paper','home','nav','theme','create']){const f='assets/kr-guide-'+name+'.png';const png=await readFile(new URL('../public/'+f,import.meta.url));assert.equal(png.readUInt32BE(0),0x89504e47);assert.ok(sw.includes(f));}assert.match(a,/releaseCatalog/);assert.match(a,/kr-release-step/);assert.match(a,/kr-release-try/);});
