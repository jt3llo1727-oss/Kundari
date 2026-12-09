import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
const source=fs.readFileSync(new URL('../public/app.js',import.meta.url),'utf8');
const fn=name=>source.split('\n').find(line=>line.startsWith('function '+name+'('));
test('library and folder share the same header and retain creation dialog',()=>{
 assert.match(fn('spacesRoot326'),/libraryHeader6363\('Mi biblioteca'/);
 assert.match(fn('spaceView326'),/libraryHeader6363\(f.name/);
 assert.match(fn('create326'),/Añadir contenido/);
 assert.match(fn('libraryContent6363'),/data-k63-lib-setting="mode"/);
});
test('library keeps root notes, nested folders, books, notes, and linked assets accessible',()=>{
 const state={folders:[{id:'a',name:'A'},{id:'b',parentId:'a',name:'B'}],notes:[{id:'n',title:'N'},{id:'o',folder:'missing',title:'O'},{id:'p',folder:'a',title:'P'},{id:'book',folder:'a',title:'Book',book:true}],files:[{id:'f',folder:'a',name:'File'}],cards:[],audio:[]};
 const ctx={state,notebookRoot:n=>n,bookKind326:n=>n.book,notebookTitle:n=>n.title,linked325:()=>false};
 const run=id=>JSON.parse(vm.runInNewContext(fn('entries326')+';JSON.stringify(entries326('+JSON.stringify(id)+'))',ctx));
 assert.deepEqual(run('').map(x=>x.key),['folder:a','note:n','note:o']);
 assert.deepEqual(run('a').map(x=>x.type),['folder','note','book','file']);
});
test('note design preferences sanitize custom options and preserve old notes defaults',()=>{
 const p=vm.runInNewContext(fn('noteDesignPrefs6363')+';noteDesignPrefs6363({sheetForm:"stack",paperColor:"invalid",sheetPattern:"grid",sheetMaterial:"bad"})');
 assert.equal(p.sheetForm,'stack');assert.equal(p.paperColor,'#fffdf9');assert.equal(p.sheetPattern,'grid');assert.equal(p.sheetMaterial,'plain');
 assert.equal(vm.runInNewContext(fn('noteDesignPrefs6363')+';noteDesignPrefs6363(null).sheetColor'),'auto');
});
