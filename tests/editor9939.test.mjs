import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const read=n=>readFileSync(new URL('../'+n,import.meta.url),'utf8');
const app=read('public/app.js'),css=read('public/styles.css');
test('common format tools are direct controls, with one numeric point field and integrated stepper',()=>{
 assert.match(app,/id="k568-font-size" type="text" inputmode="decimal"/);
 assert.doesNotMatch(app,/id="k568-size-presets"/);
 assert.match(app,/const arrows=document\.createElement/);
 for(const cmd of ['bold','italic','subscript','superscript','justifyFull','outdent','indent'])assert.ok(app.includes("'"+cmd+"'"));
 assert.match(app,/section9943\(\x27Texto\x27\)/);
});
test('style gallery uses real document formatting and existing creative studio',()=>{
 assert.match(app,/execFormat\('formatBlock',tag\)/);
 assert.match(app,/execFormat\('fontName',fontStack\(f\)\)/);
 assert.match(app,/applySize568\(size\)/);
 assert.match(app,/studio9936\('line'\)/);
 assert.match(app,/calloutStudio338\(\)/);
 assert.match(app,/block\.style\.lineHeight=String\(n\);commitEditor\(\)/);
});
test('responsive ribbon distributes tools and inherits active theme',()=>{
 assert.match(css,/grid-template-columns:repeat\(6,minmax\(0,1fr\)\)/);
 assert.match(css,/justify-content:space-between!important;gap:4px 0/);
 assert.match(css,/background:var\(--k534-chrome-bg\)!important;color:var\(--k534-chrome-ink\)/);
 assert.match(css,/\.k9939-popup\[hidden\]\{display:none!important\}/);
});
