import test from 'node:test';
import assert from 'node:assert/strict';
import {cleanBlock,blockHtml,blockSummary,blockExample,renderBlock} from '../public/interactive-blocks.js';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
const rd=p=>readFileSync(new URL('../'+p,import.meta.url),'utf8'),app=rd('public/app.js'),css=rd('public/styles.css');
test('compact toolbar keeps the original modes in only one dock, outside the category panel',()=>{
 assert.match(app,/dock.className='k9946-mode-dock'/);
 assert.match(app,/dock.append\(modes\);w.querySelector\('\.k9943-documents'\)\?\.append\(dock\)/);
 assert.doesNotMatch(app,/content.append\(d\);\}bar.remove/);
 assert.match(css,/width:min\(100%,880px\)!important/);
});
test('design gallery uses existing paper and backdrop models and saves without replacing content',()=>{
 assert.match(app,/Object.entries\(papers\).map/);
 assert.match(app,/Object.entries\(backdrops315\)/);
 assert.match(app,/commitEditor\(\);note\(\).backdrop315=backdrop315/);
 assert.match(app,/action\('k283-paper',id\)/);
 assert.match(app,/Object.entries\(designs9936\)/);
 assert.match(app,/designGallery9946\(categories.find/);
});
test('new portable blocks validate inputs and escape titles',()=>{
 for(const type of ['progress','timer']){const v=blockExample(type);assert.deepEqual(cleanBlock(v),v);assert.match(blockHtml({...v,title:'<x>'}),/&lt;x&gt;/);assert.throws(()=>cleanBlock({...v,value:Infinity}));}
 assert.equal(blockSummary({...blockExample('progress'),value:52}),'52%');
 assert.throws(()=>cleanBlock({...blockExample('progress'),value:101}));
 assert.throws(()=>cleanBlock({...blockExample('timer'),value:0}));
});
function rootFixture(){const doc={createElement(tag){return {tag,children:[],style:{},textContent:'',setAttribute(){},append(...v){this.children.push(...v);}};}};return {ownerDocument:doc,isConnected:true,children:[],replaceChildren(){this.children=[];},append(...v){this.children.push(...v);}};}
test('progress is operational, not a decorative image',()=>{const root=rootFixture();renderBlock(root,{...blockExample('progress'),value:20});const [heading,bar,input,out]=root.children;assert.equal(bar.value,20);input.value='70';input.oninput();assert.equal(bar.value,70);assert.equal(out.textContent,'70%');});
test('timer starts, pauses and resets',()=>{const root=rootFixture();renderBlock(root,{...blockExample('timer'),value:2});const [,out,start,reset]=root.children;assert.equal(out.textContent,'02:00');start.onclick();assert.equal(start.textContent,'Pausar');start.onclick();assert.equal(start.textContent,'Continuar');reset.onclick();assert.equal(out.textContent,'02:00');assert.equal(start.textContent,'Iniciar');});
test('timeline inserts editable content, escaped and with all steps',()=>{let html='';const src=app.slice(app.indexOf('function openInsert9945'),app.indexOf('// Visual design gallery'));const ctx=vm.createContext({editorPanel9940:()=>({form:(_,__,handler)=>handler}),$:()=>({}),aeSnapshot(){},proInsertBlock:s=>html=s,k24Mount(){},esc:s=>String(s).replaceAll('<','&lt;').replaceAll('>','&gt;')});vm.runInContext(src,ctx);ctx.openInsert9945('timeline')(new Map([['title','Historia'],['steps','Inicio\n<final>']]));assert.match(html,/note-timeline/);assert.match(html,/<li>Inicio<\/li><li>&lt;final&gt;<\/li>/);});
