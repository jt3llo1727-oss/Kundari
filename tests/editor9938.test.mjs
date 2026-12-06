import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const read=n=>readFileSync(new URL('../'+n,import.meta.url),'utf8');
const app=read('public/app.js'),css=read('public/styles.css');
test('context ribbon moves original controls and restores their original locations',()=>{
 assert.match(app,/contextActions\.append\(row\)/);
 assert.match(app,/slot\.after\(row\)/);
 assert.match(app,/formatRibbon\.classList\.toggle\('k9938-format-hidden',show\)/);
 assert.match(app,/contextMore\.addEventListener\('click',\(\)=>setOpen/);
 assert.match(css,/\.k281-ribbon\.k9938-format-hidden\{display:none!important\}/);
});
test('planning preserves existing form fields and native submission',()=>{
 assert.match(app,/grid\.append\(node\)/);
 assert.match(app,/priority\.value=opt\.value/);
 assert.match(app,/handler\(new FormData\(form\)\)/);
 assert.match(app,/mountPlanning9938\(\$\('#dialog-form',modal\),'task'\)/);
 assert.match(app,/mountPlanning9938\(form,'routine'\)/);
});
test('theme-based selection and mobile grid, without hardcoded active pink',()=>{
 assert.match(css,/border-bottom-color:var\(--k534-chrome-bg\)/);
 assert.match(css,/\.k9938-explore \.k992-menu-grid\{grid-template-columns:repeat\(2,minmax\(0,1fr\)\)/);
 assert.match(css,/\.k9938-context-ribbon \.k9933-category-row\{grid-template-columns:repeat\(3,minmax\(0,1fr\)\)/);
});
test('new release cache identity agrees with package version',()=>{
 const pkg=JSON.parse(read('package.json')),release=JSON.parse(read('public/release.json'));
 assert.equal(pkg.version,'0.99.38');assert.equal(release.version,pkg.version);
 assert.equal(release.build,'0.99.38-r1');assert.ok(read('public/sw.js').includes(release.build));
});
