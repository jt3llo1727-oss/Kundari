import {test} from 'node:test';
import assert from 'node:assert/strict';
import {design9936,designHtml9936,designs9936,presets9936,matches9936,offsets9936,format9936,textMatches9936} from '../public/editor9936.js';
import {isFontFile} from '../public/fonts.js';
import {matchCommands} from '../public/craft-tools.js';
import {readFileSync} from 'node:fs';
test('all creative designs generate editable markup without executable input',()=>{
 for(const style of Object.keys(designs9936)){const h=designHtml9936({style,title:'<script>alert(1)</script>',body:'<img onerror=x>',ink:'red;position:fixed',size:999});assert.doesNotMatch(h,/<script|<img|position:fixed/);assert.match(h,/^<(h[234]|p|div|hr)/);assert.doesNotMatch(h,/999px/);}
});
test('preset fields are bounded, valid and safe',()=>{
 const d=design9936({style:'fake',family:'x;position:fixed',size:-20,level:'script',radius:400});assert.equal(d.style,'line');assert.equal(d.family,'serif');assert.equal(d.size,12);assert.equal(d.level,'h2');assert.equal(d.radius,32);
 assert.deepEqual(presets9936([{id:'<img>'}]),[]);assert.equal(presets9936([{id:'ok',style:'frame',name:'Mi título'}])[0].name,'Mi título');
});
test('search is accent tolerant for commands and literal for document offsets',()=>{
 assert.equal(matches9936('Diseño del título','diseno titulo'),true);assert.equal(matches9936('Fondo','tabla'),false);assert.deepEqual(offsets9936('a.a.a.','a.'),[0,2,4]);assert.deepEqual(offsets9936('abc',''),[]);
 const node={data:'a.a.',parentElement:{closest:()=>null}},protectedNode={data:'a.a.',parentElement:{closest:()=>({})}},nodes=[node,protectedNode];
 const root={ownerDocument:{createTreeWalker(){return {nextNode:()=>nodes.shift()}}}};assert.deepEqual(textMatches9936(root,'a.').map(h=>h.offset),[0,2]);
});
test('format painter copies only expected typography properties',()=>{const result=format9936({getPropertyValue:k=>k==='color'?'#123456':k==='position'?'absolute':''});assert.deepEqual(result,{color:'#123456'});});
test('WOFF and WOFF2 headers are supported, and new slash commands exist',()=>{for(const h of ['wOFF','wOF2'])assert.ok(isFontFile(Uint8Array.from([...h].map(x=>x.charCodeAt(0)).concat(Array(8).fill(0)))));for(const q of ['Título diseñado','Recuadro diseñado','Fórmula','Archivo'])assert.ok(matchCommands(q).length);});
test('editor integrations and offline manifest are present',()=>{const app=readFileSync(new URL('../public/app.js',import.meta.url),'utf8'),sw=readFileSync(new URL('../public/sw.js',import.meta.url),'utf8');for(const n of ['studio9936','outline9936','find9936','paint9936','selection9936'])assert.match(app,new RegExp('function '+n));assert.match(sw,/'editor9936.js'/);assert.match(app,/safeClassNames.add\('k9936-designed-box'\)/);});
