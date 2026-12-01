import test from 'node:test';
import assert from 'node:assert/strict';
import {officialResources,cleanResource,filterResources} from '../public/market-model.js';
import {defaultPaperGuide} from '../public/creative.js';
test('30 official unique free editable resources',()=>{assert.equal(officialResources.length,30);assert.equal(new Set(officialResources.map(x=>x.id)).size,30);for(const r of officialResources){assert.equal(r.price,0);assert.equal(cleanResource(r).documents.length,1);assert.match(r.documents[0].html,/<h1\b/);}assert.equal(filterResources(officialResources,{free:true}).length,30);});
test('new default paper uses fine lines and valid form step',()=>{const g=defaultPaperGuide('grid');assert.equal(g.width,5);assert.equal(g.height,5);assert.equal(g.thickness,.5);assert.equal(g.opacity,32);});
