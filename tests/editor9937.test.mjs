import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {visibleTools9937,countTools9937} from '../public/editor9937.js';
import {matches9936} from '../public/editor9936.js';
const app=readFileSync(new URL('../public/app.js',import.meta.url),'utf8');
const css=readFileSync(new URL('../public/styles.css',import.meta.url),'utf8');
test('favorite menu preserves saved order, rejects unknown and duplicate keys',()=>{
 const tools=[['format','bold','B','Negrita'],['free-canvas','','layout','Lienzo']];
 assert.deepEqual(visibleTools9937(['free-canvas','missing','format:bold','free-canvas'],tools),[tools[1],tools[0]]);
 assert.deepEqual(visibleTools9937(null,tools),[]);
});
test('category search matches accents and reports actual visible results',()=>{
 const button=textContent=>({textContent,title:'',getAttribute:()=>'',classList:{toggle(k,v){this.filtered=v;}}});
 const items=[button('Diseño'),button('Tabla')];
 assert.equal(countTools9937(items,'diseno',matches9936),1);
 assert.equal(items[0].classList.filtered,false);assert.equal(items[1].classList.filtered,true);
 assert.equal(countTools9937(items,'',matches9936),2);
});
test('table removal requires confirmation and retains original operations',()=>{
 assert.match(app,/\['delete-row','delete-col'\].includes\(id\)&&!confirm/);
 assert.match(app,/changeTable\(cell,id\)/);
 assert.match(app,/k9937-table-sample/);
});
test('responsive ribbon and side panel preserve document space',()=>{
 assert.match(css,/width:calc\(100% - 382px\)/);
 assert.match(css,/flex-wrap:nowrap!important;overflow-x:auto!important/);
 assert.match(css,/\.k9935-category-pane \.k9933-category-tool/);
});
