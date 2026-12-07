import test from 'node:test';
import assert from 'node:assert/strict';
import vm from 'node:vm';
import {readFileSync} from 'node:fs';
import {textMatches9936} from '../public/editor9936.js';
const read=n=>readFileSync(new URL('../'+n,import.meta.url),'utf8'),app=read('public/app.js'),css=read('public/styles.css');
test('view preferences are validated and stored per note without changing note contents',()=>{
 const n={id:'current',html:'<p>conservar</p>'},state={profile:{view9948:{notes:{current:{layout:'invalid',theme:'bogus',grid:true,remember:'yes',x:-3,y:Infinity},other:{theme:'dark'}}}}};let saves=0;
 const c=vm.createContext({state,note:()=>n,persist:()=>saves++});
 vm.runInContext(app.slice(app.indexOf('function viewOptions9948'),app.indexOf('function applyView9948')),c);
 const v=JSON.parse(JSON.stringify(c.viewOptions9948()));assert.equal(v.layout,'');assert.equal(v.theme,'auto');assert.equal(v.remember,false);assert.equal(v.x,0);assert.equal(v.y,0);assert.equal(v.tabs,true);
 c.saveView9948({...v,layout:'double'});assert.equal(state.profile.view9948.notes.current.layout,'double');assert.equal(state.profile.view9948.notes.other.theme,'dark');assert.equal(n.html,'<p>conservar</p>');assert.equal(saves,1);
});
test('search in reading mode allows root only, retains protection of nested objects',()=>{
 const root={ownerDocument:{createTreeWalker:()=>({nextNode:()=>nodes.shift()})}},nested={};
 const safe={data:'nota NOTA',parentElement:{closest:()=>root}},unsafe={data:'nota',parentElement:{closest:()=>nested}};let nodes=[safe,unsafe];
 assert.equal(textMatches9936(root,'nota',{caseSensitive:false}).length,0);nodes=[safe,unsafe];assert.equal(textMatches9936(root,'nota',{caseSensitive:false,includeReadOnlyRoot:true}).length,2);
});
test('the top navigation has one search and no detached duplicated utility bar',()=>{
 assert.match(app,/mountSearch9948\(w,tabs\)/);assert.match(app,/list\.insertAdjacentHTML\('beforeend',btn\('\+','new-note'/);
 assert.doesNotMatch(app,/\.k9943-documents'\)\?\.append\(utilities\)/);
 assert.match(css,/grid-template-columns:repeat\(6,minmax\(0,1fr\)\) 38px/);
 assert.match(css,/data-view9948.*\.k533-tab:is/);
});
test('double pages retain the vertical editor and wide mode does not create a canvas',()=>{
 assert.match(app,/\['Doble página','vertical','double'\]/);assert.match(app,/\['Sin límites','continuous','wide'\]/);
 assert.match(css,/data-view9948=double.*grid-template-columns:repeat\(2,var\(--pw\)\)/);assert.match(app,/function k215FlatHtml/);
});
test('search safely renders snippets and opens real sources, split only offers supported content',()=>{
 assert.match(app,/mark\.textContent=snippet\.slice/);assert.match(app,/openNote\(n\.id\)/);assert.match(app,/referenceDialog312\('pdf'\)/);assert.match(app,/filter!=='pdf'\|\|filePreview312\(f\)==='pdf'/);
 assert.match(app,/r\.kind==='note'\)\{const sync=/);
});
