import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const read=p=>readFileSync(new URL('../'+p,import.meta.url),'utf8');
const app=read('public/app.js'),css=read('public/styles.css');
const home=app.slice(app.indexOf(' // Inicio: keep original command nodes'),app.indexOf('\nfunction mountEditorial9932'));
test('Inicio consists of five independent named sections and existing controls',()=>{
 for(const name of ['Texto','Color','Organización','Estilos de escritura','Revisión'])assert.ok(home.includes("section9943('"+name+"'"));
 assert.match(home,/styleSearch\.oninput=renderStyles/);assert.match(home,/original\.hidden=true/);
 assert.match(home,/ctl\.querySelector\('\.k9941-color-picker'\)\?\.remove\(\)/);
});
test('sidebar and document use distinct responsive grid regions',()=>{
 assert.match(css,/grid-template-rows:auto auto minmax\(0,1fr\)/);
 assert.match(css,/grid-column:2!important;grid-row:3!important;position:sticky/);
 assert.match(css,/grid-column:1!important;grid-row:3!important/);
 assert.match(css,/max-height:min\(65dvh,600px\)/);
});
test('editing operations protect document objects and use existing saving engine',()=>{
 assert.match(home,/r\.toString\(\)===text&&useRange\(r\)/);
 assert.match(home,/querySelectorAll\('\[contenteditable=false\],\.k9926-math'\)/);
 assert.match(home,/n\.replaceData\(start,end-start/);
 assert.match(home,/commitEditor\(\);updateWords\(\)/);
 assert.match(app,/applySize568\(size\)/);
 assert.match(home,/find9936\(true\)/);
 assert.match(home,/panel\.form\('Párrafo'/);
});
