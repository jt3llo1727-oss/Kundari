import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
const app=readFileSync(new URL('../public/app.js',import.meta.url),'utf8');
const css=readFileSync(new URL('../public/styles.css',import.meta.url),'utf8');
const body=app.slice(app.indexOf('function applySize568(field)'),app.indexOf("\ndocument.addEventListener('beforeinput',e=>{\n const pending=pending568"));
function fixture({left='antes seleccionado',right='segundo después',start=6,end=7,title=false}={}){
 const el=(tag,blocked=false)=>({tagName:tag,style:{},nodeType:1,children:[],closest(){return blocked?this:null;},append(n){if(n.parentElement){const list=n.parentElement.children;list.splice(list.indexOf(n),1);}this.children.push(n);n.parentElement=this;}});
 const ed=el('DIV'),p=el('P'),strong=el('STRONG'),locked=el('SPAN',true);ed.append(p);p.append(strong);p.append(locked);
 const txt=(str)=>({nodeType:3,data:str,get length(){return this.data.length;},before(n){const list=this.parentElement.children;list.splice(list.indexOf(this),0,n);n.parentElement=this.parentElement;},splitText(i){const n=txt(this.data.slice(i));this.data=this.data.slice(0,i);const list=this.parentElement.children;list.splice(list.indexOf(this)+1,0,n);n.parentElement=this.parentElement;return n;}});
 const a=txt(left),b=txt(right),c=txt('no cambiar');strong.append(a);p.append(b);locked.append(c);
 const range={startContainer:a,endContainer:b,startOffset:start,endOffset:end,collapsed:false,cloneRange(){return this;},intersectsNode(n){return [a,b,c].includes(n);}};
 let r=range,saves=0,notices=[],titleValue;const sel={rangeCount:1,anchorNode:a,focusNode:b,getRangeAt(){return r;},removeAllRanges(){},addRange(v){r=v;}};
 ed.contains=n=>!!n;
 const doc={createTreeWalker(){const nodes=[a,b,c];return {nextNode(){this.currentNode=nodes.shift();return !!this.currentNode;}};},createElement:el,createRange(){return {setStart(n,i){this.startContainer=n;this.startOffset=i;},setEnd(n,i){this.endContainer=n;this.endOffset=i;},cloneRange(){return this;}};}};
 const ctx={document:doc,NodeFilter:{SHOW_TEXT:4},$:()=>ed,getSelection:()=>sel,selection:range,titleTarget25:false,pending568:null,isTitle25:()=>title,setTitle25:v=>{titleValue=v;},restoreSelection:()=>ed,commitEditor:()=>saves++,updateWords(){},toast:m=>notices.push(m)};
 vm.createContext(ctx);vm.runInContext(body,ctx);
 return {ctx,p,strong,locked,run:value=>{const field={value};ctx.applySize568(field);return {field,saves,notices,titleValue,range:r};}};
}
test('manual point size changes just selected text across existing formatted elements, not adjacent or protected text',()=>{
 const f=fixture(),result=f.run('24');
 assert.equal(f.strong.children[0].data,'antes ');
 assert.equal(f.strong.children[1].style.fontSize,'24pt');
 assert.equal(f.strong.children[1].children[0].data,'seleccionado');
 const second=f.p.children.find(n=>n.style?.fontSize==='24pt');
 assert.equal(second.children[0].data,'segundo');
 assert.equal(f.p.children.at(-1).data,' después');
 assert.equal(f.locked.children[0].data,'no cambiar');
 assert.equal(result.field.value,'24');
 assert.equal(result.saves,2);
 assert.equal(result.range.startContainer.data,'seleccionado');
 assert.equal(result.range.endContainer.data,'segundo');
});
test('decimal point sizes, invalid sizes, and title use existing title model',()=>{
 const custom=fixture();assert.equal(custom.run('18,5').field.value,'18.5');assert.equal(custom.strong.children[1].style.fontSize,'18.5pt');
 const invalid=fixture();assert.equal(invalid.run('200').saves,0);assert.equal(invalid.strong.children.length,1);
 const title=fixture({title:true});assert.equal(title.run('24').titleValue.size,32);
});
test('Inicio integrates the size stepper and replaces text-only menus with actual graphics',()=>{
 const home=app.slice(app.indexOf('function mountFormat9939'),app.indexOf('function mountEditorial9932'));
 assert.match(home,/sizeBox\.append\(arrows\)/);assert.doesNotMatch(home,/resizeFont|const sizePicker=trigger/);
 for(const cmd of ['bold','italic','subscript','superscript','justifyLeft','justifyCenter','justifyRight','justifyFull','indent','outdent'])assert.match(home,new RegExp(cmd+":'M"));
 assert.match(home,/k9943-icons/);assert.match(home,/colorPref533\(kind\)\.opacity/);assert.match(home,/sizeBox\.addEventListener\('pointerdown'/);
 assert.match(css,/\.k9943-icons\{display:grid;grid-template-columns:repeat\(auto-fit,minmax\(32px,1fr\)\)/);
});
