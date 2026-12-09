import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
import {cleanDesign64,galleryInput64,officialDesigns64} from '../public/gallery9964.js';
import {syncPath559} from '../sync559.mjs';
const source=fs.readFileSync(new URL('../public/app.js',import.meta.url),'utf8');
const fn=name=>source.split('\n').find(line=>line.startsWith('function '+name+'('));
test('shared header reused by library and adaptive home; notebook shares folder header',()=>{
 assert.match(fn('libraryHeader6363'),/sharedHeader64\(title,description\)/);
 assert.match(fn('adaptiveHome9913'),/sharedHeader64\('Inicio'/);
 assert.match(fn('notebookView64'),/libraryHeader6363/);
 assert.match(fn('sharedHeader64'),/globalUtilities9962\(true\)/);
});
test('root filter includes nested notes and distinguishes empty notebook containers',()=>{
 const state={folders:[{id:'f',name:'F'}],notes:[{id:'b',folder:'f',notebookContainer64:true,title:'B'},{id:'n',folder:'f',parentId:'b',title:'N'}],files:[],audio:[],cards:[]};
 const ctx={state,notebookRoot:n=>n.parentId?state.notes[0]:n,bookKind326:n=>n.notebookContainer64,notebookTitle:n=>n.title,notebookPages:()=>state.notes,linked325:()=>false,page:'notebook64',activeBook64:'b',folder:'f',query:'',flexPrefs:()=>({kind326:'note'})};
 const run=expr=>JSON.parse(vm.runInNewContext(fn('allLibrary64')+';'+fn('visibleLibrary64')+';JSON.stringify('+expr+')',ctx));
 assert.deepEqual(run('allLibrary64()').map(x=>x.type),['folder','book','note']);
 assert.deepEqual(run('visibleLibrary64()').map(x=>x.id),['n']);
 ctx.page='spaces';assert.equal(run('visibleLibrary64()').length,3);
});
test('starter hierarchy is generated only once and preserves guide text',()=>{
 let i=0;const n={id:'n',title:'Cómo empezar con Kundari',html:'<p>Contenido original</p>'};
 const state={profile:{},folders:[],notes:[n]},ctx={state,introNote:()=>n,starterOnly578:()=>true,uid:()=>String(++i),makeNote:(title,folder)=>({id:String(++i),title,folder})};
 vm.runInNewContext(fn('ensureWelcome64')+';ensureWelcome64();ensureWelcome64()',ctx);
 assert.equal(state.folders.length,1);assert.equal(state.notes.length,2);
 assert.equal(n.folder,state.folders[0].id);assert.equal(n.parentId,state.notes[1].id);assert.ok(n.html.includes('Contenido original'));
 n.html='edición';vm.runInNewContext(fn('ensureWelcome64')+';ensureWelcome64()',ctx);assert.equal(n.html,'edición');
});
test('gallery is appearance-only, bounded, no input prototype abuse',()=>{
 const style=cleanDesign64({color:'#AB1234',pattern:'grid',title:'PRIVATE',html:'PRIVATE',owner:'PRIVATE',image:'PRIVATE',toString:'bad',spineWidth:999,patternInk:'url(evil)'});
 assert.deepEqual(style,{color:'#ab1234',pattern:'grid',spineWidth:18});
 assert.equal(galleryInput64({kind:'other',title:'x',style}),null);
 assert.equal(officialDesigns64.length,3);
});
test('gallery API accepts only read and explicit authenticated write verbs',()=>{
 assert.equal(syncPath559('/api/account/gallery64','GET'),true);
 assert.equal(syncPath559('/api/account/gallery64','POST'),true);
 assert.equal(syncPath559('/api/account/gallery64','DELETE'),false);
});
