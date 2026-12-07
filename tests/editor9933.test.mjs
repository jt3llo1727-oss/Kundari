import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {palette530} from '../public/appearance530.js';
import {contrast} from '../public/personalization.js';
const source=readFileSync(new URL('../public/app.js',import.meta.url),'utf8');
const css=readFileSync(new URL('../public/styles.css',import.meta.url),'utf8');
const study=readFileSync(new URL('../public/study-center.js',import.meta.url),'utf8');
const category=source.slice(source.indexOf('function mountCategoryRibbon9933'),source.indexOf('\nfunction render(){',source.indexOf('function mountCategoryRibbon9933')));
test('editor categories reuse existing buttons and preserve unused actions',()=>{
 for(const id of ['insert','design','draw','study','view'])assert.match(category,new RegExp("section\\('"+id+"'"));
 assert.match(category,/row\.append\(b\)/);
 assert.match(category,/leftovers=\[\.\.\.original,\.\.\.viewButtons\]\.filter\(b=>!used\.has\(b\)\)/);
 for(const name of ['insert-image','insert-table','insert-formula','k18-import','k16-columns','k26-pages','k315-background','creative-paper','tutor400','vivum380','k216-ask'])assert.ok(category.includes(name),name);
 assert.doesNotMatch(category,/ed\.innerHTML\s*=|state\.notes\s*=/);
});
test('study and drawing shortcuts route to the real existing modules',()=>{
 assert.match(source,/case 'k9933-draw':drawDialog\(id\)/);
 assert.match(source,/initialSettings:settings\|\|inkSettings9947\(/);
 assert.match(source,/case 'k9933-study':studyEntry9933=\['cards','exam','bank','errors','stats','research'\]/);
 assert.match(study,/initialTab='overview'/);
 assert.match(source,/markup33\(example33\('map'\)\)/);
 assert.match(source,/resume490:\{mode:'oral'\}/);
});
test('contrast uses semantic active ink on custom themes',()=>{
 for(const hex of ['#5a0f14','#846321','#4c6752','#f4a8b9','#222222','#ffffff','#7c3aed'])for(const mode of ['light','dark']){
  const p=palette530(hex,mode);assert.ok(contrast(p.activeBg,p.activeInk)>=4.5,`${hex} ${mode}`);
 }
 assert.match(css,/color:var\(--k530-active-ink,var\(--white,#fff\)\)!important/);
});
test('responsive categories use container width and preserve collapsed controls',()=>{
 assert.match(css,/container-type:inline-size/);
 assert.match(css,/@container \(max-width:600px\)/);
 assert.match(css,/grid-template-columns:repeat\(3,minmax\(0,1fr\)\)/);
 assert.match(source,/rich\.append\(g\)/);
 assert.match(source,/slot\.after\(el\)/);
 assert.match(source,/observer\.disconnect\(\)/);
});
