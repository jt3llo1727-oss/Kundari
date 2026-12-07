import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {reviewText9949,dictionary9949,applyReview9949} from '../public/review9949.js';
const read=p=>readFileSync(new URL('../'+p,import.meta.url),'utf8'),app=read('public/app.js'),css=read('public/styles.css');
test('local review suggests real repetitions and spacing without mutation or network',()=>{
 const input='El corazón corazón late  regularmente , sin cambios.';
 const issues=reviewText9949(input);
 assert.equal(issues.length,3);
 assert.equal(issues[0].original,'corazón corazón');assert.equal(issues[0].replacement,'corazón');
 for(const i of issues)assert.equal(input.slice(i.offset,i.offset+i.original.length),i.original);
 assert.deepEqual(reviewText9949(input,{grammar:false,writing:false}),[]);
 assert.equal(reviewText9949(input,{dictionary:['CORAZÓN'],writing:false}).length,1);
 assert.deepEqual(reviewText9949('El corazón late regularmente.'),[]);
});
test('dictionary deduplicates case and preserves accented medical terms',()=>{
 assert.deepEqual(dictionary9949([' ECG ','ecg','CARDÍACO','cardíaco','', 'x'.repeat(121)]),['ecg','cardíaco']);
 assert.deepEqual(dictionary9949(undefined),[]);assert.equal(dictionary9949(Array.from({length:400},(_,i)=>'t'+i)).length,300);
});
test('accepting suggestion verifies current text before modifying a single text node',()=>{
 const node={isConnected:true,data:'El el corazón',replaceData(i,n,r){this.data=this.data.slice(0,i)+r+this.data.slice(i+n);}};
 const issue=reviewText9949(node.data)[0];assert.ok(applyReview9949(node,issue));assert.equal(node.data,'El corazón');assert.equal(applyReview9949(node,issue),false);
 node.isConnected=false;assert.equal(applyReview9949(node,reviewText9949('El el')[0]),false);
});
test('live editor navigation escapes legacy class styles and preserves one click handler',()=>{
 assert.match(app,/tabs.className='k9949-nav k9950-category-row'/);assert.match(app,/b.className='k9949-nav-tab k9950-category'/);
 assert.match(app,/b.removeAttribute\('data-action'\)/);assert.match(app,/closest\('\[data-editor-tab9949\]'\)/);
 assert.match(css,/k9950-category-row>\.k9950-category\[aria-expanded=true\]/);
 assert.match(css,/grid-template-columns:repeat\(6,minmax\(0,1fr\)\) 40px!important/);
});
test('new review and templates keep protected content out of modification and preview active content',()=>{
 assert.match(app,/closest\('\[contenteditable=false\],pre,code,script,style'\)/);
 assert.match(app,/node.data.slice\(0,300\)/);assert.match(app,/source.innerHTML=sanitize\(html\)/);
 assert.match(app,/Papel y fondo del documento/);assert.match(app,/Color de la hoja/);
 assert.match(css,/k9949-switch input:checked\+i::after/);assert.match(css,/k9949-kiremi-mark.*mask:url\('assets\/kairumi-sun-mask.svg'\)/);
});
