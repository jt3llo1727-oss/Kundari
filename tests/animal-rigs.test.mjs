import test from 'node:test';
import assert from 'node:assert/strict';
import {animalPose,animalMarkup} from '../public/animal-rigs.js';
import {readFile} from 'node:fs/promises';
for(const species of ['Cerbero','Camaleón']){
 test(`${species}: cuatro patas, ciclo continuo y recuperación individual`,()=>{const a=animalPose(species,'walk',.12),b=animalPose(species,'walk',.62);assert.equal(a.legs.length,4);assert.deepEqual(animalPose(species,'walk',0),animalPose(species,'walk',1));for(let i=0;i<4;i++)assert.notDeepEqual(a.legs[i].foot,b.legs[i].foot);for(let i=0;i<100;i++){const p=animalPose(species,'walk',i/100);assert.ok(p.legs.every(l=>[...l.hip,...l.knee,...l.foot].every(Number.isFinite)));}});
 test(`${species}: salto recoge patas, descanso cierra ojos`,()=>{const a=animalPose(species,'idle'),b=animalPose(species,'jump',0,.5),c=animalPose(species,'sleep');assert.ok(b.legs.every((l,i)=>l.foot[1]<a.legs[i].foot[1]));assert.ok(c.closed);assert.ok(c.crouch>0);});
}
test('Cerbero tres cabezas distintas, camaleón mirada y cola',()=>{assert.equal((animalMarkup('Cerbero').match(/data-head="/g)||[]).length,3);const p=animalPose('Cerbero','walk',.2);assert.equal(new Set(p.headAngles).size,3);assert.notEqual(animalPose('Camaleón','walk',.2).eyeOffset,animalPose('Camaleón','walk',.7).eyeOffset);assert.match(animalMarkup('Camaleón'),/data-part="tail"/);});
test('integración de todos los modelos y caché nueva',async()=>{const read=async x=>readFile(new URL('../public/'+x,import.meta.url),'utf8');assert.match(await read('pet-motion.js'),/createAnimalRig\(rigHost,profile.pet\)/);assert.match(await read('sw.js'),/kundari-0\.99.*animal-rigs.js/);assert.match(await read('pet-motion.js'),/createRealFerret/);});
