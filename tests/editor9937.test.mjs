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

test('search hides unrelated groups, expands matches and restores original disclosure state',async()=>{
 const {filterGroups9937}=await import('../public/editor9937.js');
 const classes=()=>{const s=new Set();return {toggle(k,v){if(v)s.add(k);else s.delete(k)},contains:k=>s.has(k)};};
 function group(label,items,open=false){
  const g={tagName:'DETAILS',open,classList:classes(),closest:()=>null,querySelector:()=>({textContent:label}),querySelectorAll:()=>g.items};
  g.items=items.map(textContent=>({textContent,title:textContent,getAttribute:()=>null,classList:classes(),closest:q=>q==='[hidden]'?null:g}));
  return g;
 }
 const first=group('Diseño',['Galería','Fuentes']),second=group('Exportar',['PDF','Word'],true);
 const root={querySelectorAll:q=>q==='button'?[...first.items,...second.items]:[first,second]};
 const opened=new Map();
 assert.equal(filterGroups9937(root,'galeria',matches9936,opened),1);
 assert.equal(first.open,true);assert.equal(second.classList.contains('k9936-filtered'),true);
 assert.equal(filterGroups9937(root,'exportar',matches9936,opened),2);
 assert.equal(first.classList.contains('k9936-filtered'),true);assert.equal(second.classList.contains('k9936-filtered'),false);
 assert.equal(filterGroups9937(root,'',matches9936,opened),4);
 assert.equal(first.open,false);assert.equal(second.open,true);assert.equal(opened.size,0);
 assert.ok([first,second,...first.items,...second.items].every(x=>!x.classList.contains('k9936-filtered')));
});
test('R3 adds category icons and accessible labels without replacing original actions',()=>{
 assert.match(app,/tab\.setAttribute\('aria-label',label\)/);
 assert.match(app,/filterGroups9937\(body,filter\.value,matches9936,openedGroups\)/);
 assert.match(css,/0\.99\.37 R3 — compact editorial chrome/);
 assert.match(css,/background:color-mix\(in srgb,var\(--k534-chrome-bg\) 5%,var\(--panel\)\)/);
 assert.match(css,/k9935-category-pane\[data-searching=true\]/);
});
