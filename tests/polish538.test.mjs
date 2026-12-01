import test from 'node:test';
import assert from 'node:assert/strict';
import {officialResources} from '../public/market-model.js';
import {freshWorkspace} from '../public/first-experience.js';
import {initial} from '../public/model.js';
test('all thirty official templates remain independently editable with practice content',()=>{assert.equal(officialResources.length,30);assert.equal(new Set(officialResources.map(x=>x.id)).size,30);assert.equal(new Set(officialResources.map(x=>x.documents[0].html)).size,30);for(const r of officialResources){assert.ok(r.documents[0].html.includes('border-bottom:1px solid')||r.documents[0].html.includes('Mi respuesta'));assert.equal(r.author,'Kundari');assert.ok(r.settings);}});
test('fresh workspace resets the first-use guide',()=>{const s=freshWorkspace(initial);assert.equal(s.profile.onboarded,false);assert.deepEqual(s.profile.tour537,{active:true,seen:[]});});
