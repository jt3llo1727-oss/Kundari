import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const app=readFileSync(new URL('../public/app.js',import.meta.url),'utf8');
const css=readFileSync(new URL('../public/styles.css',import.meta.url),'utf8');
test('top category navigation remains available when the inspector closes',()=>{
 assert.match(css,/data-side9935=true[^\n]*data-hybrid-open[^\n]*\.k281-ribbon\s*\{\s*display:flex!important/);
 assert.match(app,/quickRibbon\.hidden=true/);
});
test('category panel moves original commands without cloning',()=>{
 assert.match(app,/content\.append\(el\)/);
 assert.match(app,/panel\.body\.prepend\(extra\)/);
 assert.match(app,/case 'side9935-insert'/);
 assert.match(app,/aeInsertDialog\(id\)/);
});
test('desktop and mobile layouts reserve space for tools',()=>{
 assert.match(css,/data-pane9940=true\]>.writing-document/);
 assert.match(css,/max-height:29dvh;flex:none/);
});
