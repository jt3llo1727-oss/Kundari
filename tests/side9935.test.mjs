import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const app=readFileSync(new URL('../public/app.js',import.meta.url),'utf8');
const css=readFileSync(new URL('../public/styles.css',import.meta.url),'utf8');
test('fixed ribbon remains available even when the category panel closes',()=>{
 assert.match(css,/data-side9935=true[^\n]*data-hybrid-open[^\n]*\.k281-ribbon\s*\{\s*display:flex!important/);
 assert.match(app,/pane\.hidden=!on\|\|id==='start'\|\|w\.dataset\.side9935!=='true'/);
});
test('category panel moves original commands without cloning',()=>{
 assert.match(app,/for\(const el of slots\.keys\(\)\)if\(el\.parentElement!==body\)body\.append\(el\)/);
 assert.match(app,/\.k9935-category-pane button,\.k9929-panel-list button/);
 assert.match(app,/case 'side9935-insert'/);
 assert.match(app,/aeInsertDialog\(id\)/);
});
test('desktop and mobile layouts reserve space for tools',()=>{
 assert.match(css,/has\(>\.k9935-category-pane:not\(\[hidden\]\)\)>.writing-document/);
 assert.match(css,/max-height:29dvh;flex:none/);
});
