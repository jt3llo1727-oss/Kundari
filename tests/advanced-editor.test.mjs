import test from 'node:test';import assert from 'node:assert/strict';
import {aePoints,aeChart,aeFlow,aeCallout,aeHeading,aeDecoration,aeColumns,aeColor,aeNumber} from '../public/advanced-editor.js';
test('advanced chart numeric validation',()=>{assert.deepEqual(aePoints('A | 0\nB | 35.5'),[{label:'A',value:0},{label:'B',value:35.5}]);for(const x of ['A','A | -1','A | Infinity','A | ','| 2'])assert.throws(()=>aePoints(x));});
test('chart markup is escaped, scaled',()=>{const html=aeChart('<script>','A | 10\nB | 20','#123456');assert.match(html,/&lt;script&gt;/);assert.match(html,/width:50\.00%/);assert.match(html,/width:100\.00%/);assert.doesNotMatch(html,/<script>/);});
test('flow uses horizontal arrows, rejects invalid steps',()=>{assert.match(aeFlow('Flujo','A\nB\nC','#123456'),/ae-arrow/);assert.throws(()=>aeFlow('Flujo','A'));});
test('callout and titles escape input and validate colors',()=>{assert.match(aeCallout('A','<img>','bad','#123456'),/&lt;img&gt;/);assert.match(aeHeading('A','banner','#123456','#abcdef'),/background-color:#123456/);assert.equal(aeColor('red;position:fixed'),'#92715d');});
test('column distribution and decorative elements',()=>{assert.match(aeColumns(3),/1fr 1fr 1fr/);assert.match(aeColumns(2,true),/3fr 2fr/);assert.match(aeDecoration('','rule','#abcdef','#123456'),/<hr/);assert.equal(aeNumber('NaN',1,5,3),3);});
