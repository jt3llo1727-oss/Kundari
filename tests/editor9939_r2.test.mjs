import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {creativeItems,creativeBlock} from '../public/creative.js';
const read=n=>readFileSync(new URL('../'+n,import.meta.url),'utf8');
const app=read('public/app.js'),css=read('public/styles.css');
const section=(a,b)=>app.slice(app.indexOf(a),app.indexOf(b,app.indexOf(a)+a.length));
test('one contextual panel; category switches do not automatically open duplicate tools',()=>{
 const mount=section('function mountHybrid9934','function render()');
 assert.match(mount,/content.append\(el\)/);
 assert.match(mount,/slot.after\(el\)/);
 assert.doesNotMatch(mount,/panel.open\(/);
 assert.match(app,/w.querySelectorAll\('\.k9929-panel'\).forEach\(p=>p.remove\(\)\)/);
});
test('gallery previews use the actual inserted structures and no modal',()=>{
 for(const [id] of creativeItems){const html=creativeBlock(id);assert.match(html,/note-creative/);assert.ok(html.endsWith('<p><br></p>'));}
 const gallery=section('function blockGallery9940','function mountHybrid9934');
 assert.match(gallery,/preview.innerHTML=creativeBlock\(id\)/);
 assert.match(gallery,/proInsertBlock\(creativeBlock\(id\)\)/);
 assert.doesNotMatch(gallery,/openDialog\(/);
 assert.match(gallery,/panel.open\(/);
});
test('normal paragraphs are not selected objects; legacy contextual actions are reused',()=>{
 const context=section('function aeMount','function aeStudio');
 const semantic=context.match(/const semantic='([^']+)'/)[1].split(',');
 assert.ok(semantic.includes('img'));assert.ok(semantic.includes('td'));assert.ok(semantic.includes('.note-creative'));
 for(const t of ['p','div','h1','h2','li'])assert.ok(!semantic.includes(t));
 assert.match(app,/body.querySelector\('\.k26-context'\)/);
 assert.match(app,/panel.body.prepend\(extra\)/);
 assert.match(css,/\.tool-dock \.k26-context\{display:none!important\}/);
});
test('ribbon fills its width; panel and gallery adapt and respect theme',()=>{
 assert.match(css,/data-editor9939=true[^\n]*grid-template-columns:repeat\(auto-fit,minmax\(min\(100%,90px\),1fr\)\)/);
 assert.match(css,/\.k9940-gallery\{display:grid;grid-template-columns:repeat\(2,minmax\(0,1fr\)\)/);
 assert.match(css,/\.k9940-panel\{[^\n]*background:var\(--panel\);color:var\(--ink\)/);
 assert.match(css,/data-pane9940=true\]>.writing-document\{width:calc\(100% - 400px\)/);
});
