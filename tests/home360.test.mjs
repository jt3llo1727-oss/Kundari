import test from 'node:test';
import assert from 'node:assert/strict';
import {month360,studyWeek360,descriptions360,catalog359,layout359} from '../public/home359.js';
test('Calendar has seven columns and correct Monday-first November 2026',()=>{const a=month360(new Date(2026,10,29));assert.equal(a.length,42);assert.equal(a[6],1);assert.equal(a[34],29);assert.equal(a[35],30);assert.equal(a.filter(x=>x!==null).length,30);});
test('Leap year and Sunday offset',()=>{const a=month360(new Date(2024,1,1));assert.equal(a[3],1);assert.equal(a.filter(x=>x!==null).length,29);assert.equal(a.length%7,0);});
test('Study week uses local date and actual logs',()=>{const a=studyWeek360([{date:'2026-11-29',minutes:25},{date:'2026-11-29',minutes:15},{date:'2026-11-22',minutes:99}],new Date(2026,10,29));assert.equal(a.length,7);assert.equal(a[0].date,'2026-11-23');assert.equal(a[6].minutes,40);assert.equal(a.reduce((s,x)=>s+x.minutes,0),40);});
test('Every catalog entry has a description; existing home preferences persist',()=>{assert.deepEqual(Object.keys(descriptions360).sort(),Object.keys(catalog359).sort());assert.equal(layout359({home359:{order:['calendar'],sizes:{calendar:'large'}}}).sizes.calendar,'large');});
