import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {coinArt9957,planPrice9956,quote9956} from '../public/membership9956.js';
test('six packages have distinct embossed sun coins with unique gradient IDs',()=>{
 for(let i=1;i<=6;i++){const a=coinArt9957(i),b=coinArt9957(i);assert.equal((a.match(/rotate\(330\)/g)||[]).length,i);assert.notEqual(a,b);assert.match(a,/linearGradient/);}
 assert.match(coinArt9957(1,true),/viewBox="0 0 128 76"/);
});
test('membership detail has centered hero, responsive plan comparisons, custom packages and actual profile form',()=>{
 const m=readFileSync('public/membership9956.js','utf8'),a=readFileSync('public/app.js','utf8'),c=readFileSync('public/styles.css','utf8');
 for(const name of ['k57-page-hero','k57-plan-facts','k57-benefit-grid','k57-packs','k57-custom'])assert.ok(m.includes(name));
 assert.match(m,/benefit:/);assert.match(a,/k57-edit-fields/);assert.match(a,/k57-upload/);
 assert.match(c,/k57-coin-art\{width:116px!important/);
 assert.equal(planPrice9956('premium','month'),149);assert.equal(quote9956(1000).cents,19900);
});
