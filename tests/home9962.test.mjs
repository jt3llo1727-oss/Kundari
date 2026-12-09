import test from 'node:test';
import assert from 'node:assert/strict';
import {default359,layout359,homeFavorites9962,week9962,catalog359} from '../public/home359.js';
import {todaySummary,toggleRoutine} from '../public/workspace27.js';
test('defaults use Mi día and Mi rutina; explicit custom setups and optional widgets remain available',()=>{
 assert.deepEqual(default359().order,['day','routines']);
 for (const k of ['ai','progress','focus','quick','recents','pet'])assert.ok(k in catalog359);
 const original={home359:{order:['progress','focus','recents'],sizes:{progress:'small'},colors:{focus:'accent'}}};
 const copy=structuredClone(original);assert.deepEqual(layout359(original).order,copy.home359.order);assert.deepEqual(original,copy);
 assert.deepEqual(layout359({home359:{order:[]}}).order,[]);
});
test('favorites preserve saved order and deliberate empty selection, disregard invalid duplicates',()=>{
 assert.deepEqual(homeFavorites9962({homeFavorites9962:['study','spaces','study','xyz']}),['study','spaces']);
 assert.deepEqual(homeFavorites9962({homeFavorites9962:[]}),[]);
 assert.equal(homeFavorites9962().length,6);
});
test('week uses local dates and crosses month and year boundaries',()=>{
 const w=week9962('2027-01-01');assert.equal(w[0].date,'2026-12-28');assert.equal(w[6].date,'2027-01-03');assert.equal(w.length,7);
});
test('routine toggle and counts operate on real state for a selected day',()=>{
 const day='2026-12-08',s={tasks:[],routines27:{items:[{id:'r',title:'Leer',days:[1]}],done:{}}};
 assert.equal(todaySummary(s,day).done,0);toggleRoutine(s,'r',day);
 assert.equal(todaySummary(s,day).done,1);assert.equal(todaySummary(s,'2026-12-09').done,0);
 toggleRoutine(s,'r',day);assert.equal(todaySummary(s,day).done,0);
});
test('row packing avoids empty columns without reordering widgets',async()=>{
 const {pack9962}=await import('../public/home359.js');
 const p={order:['day','flash','audio','calendar'],sizes:{day:'medium',flash:'small',audio:'medium',calendar:'large'}};
 assert.deepEqual(pack9962(p),{day:3,flash:3,audio:6,calendar:6});
 assert.deepEqual(pack9962(p,2),{day:2,flash:2,audio:2,calendar:2});
 assert.deepEqual(pack9962(default359()),{day:3,routines:3});
});
