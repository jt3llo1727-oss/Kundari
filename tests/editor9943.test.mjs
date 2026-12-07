import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import {findOffsets9943,textMatches9936} from '../public/editor9936.js';
const read=n=>readFileSync(new URL('../'+n,import.meta.url),'utf8');
const app=read('public/app.js'),css=read('public/styles.css');
test('42 style choices retain six heading levels and all four categories',()=>{
 const code=app.slice(app.indexOf('const editorStyles9943='),app.indexOf('function mountFormat9939'));
 const styles=vm.runInNewContext(code+'\nJSON.stringify(editorStyles9943)');const a=JSON.parse(styles);
 assert.equal(a.length,42);assert.equal(new Set(a.map(x=>x.id)).size,42);
 assert.deepEqual(Object.fromEntries(['basic','decorative','academic','special'].map(g=>[g,a.filter(x=>x.group===g).length])),{basic:10,decorative:10,academic:12,special:10});
 for(let n=1;n<=6;n++)assert.ok(a.some(x=>x.tag==='h'+n));assert.ok(a.some(x=>x.id==='decorative-16'&&x.name==='Título numerado'));assert.ok(a.some(x=>x.id==='special-41'&&x.name==='Letra capitular'));
});
test('literal search supports explicit case and whole-word options without interpreting regex',()=>{
 assert.deepEqual(findOffsets9943('a.a. A.A.','a.',{caseSensitive:false}),[0,2,5,7]);
 assert.deepEqual(findOffsets9943('pan PAN pantalla empanada pan.','pan',{caseSensitive:false,wholeWord:true}),[0,4,26]);
 assert.deepEqual(findOffsets9943('[x] [y] [x]','[x]'),[0,8]);
 assert.deepEqual(findOffsets9943('árbol Árbol','árbol',{caseSensitive:false,wholeWord:true}),[0,6]);
});
test('search excludes protected nodes, supports case insensitive replacement targets',()=>{
 const safe={data:'nota NOTA',parentElement:{closest:()=>null}},unsafe={data:'nota',parentElement:{closest:()=>true}},nodes=[safe,unsafe],root={ownerDocument:{createTreeWalker:()=>({nextNode:()=>nodes.shift()})}};
 assert.deepEqual(textMatches9936(root,'nota',{caseSensitive:false}).map(h=>[h.node===safe,h.offset]),[[true,0],[true,5]]);
});
test('no duplicate category panel or horizontal tools ribbon; closing only affects the panel',()=>{
 assert.match(app,/content\.append\(formatRibbon\)/);
 assert.match(app,/expanded=!same\|\|!expanded\|\|!panel\.pane\.hidden/);
 assert.match(app,/side\.hidden=!expanded/);
 assert.match(css,/data-pane9940=true\]>\.k9943-sidebar\{display:none!important\}/);
 assert.match(css,/grid-template-columns:minmax\(0,1fr\) minmax\(0,var\(--k9943-width\)\)/);
});
test('reordering and closing tabs preserve notes and explicitly reopen them',()=>{
 assert.match(app,/state\.profile\.closedTabs9943=\[id,/);
 assert.match(app,/state\.profile\.closedTabs9943=\(state\.profile\.closedTabs9943\|\|\[\]\)\.filter/);
 assert.match(app,/a\.splice\(i,1\);a\.splice\(j,0,from\);state\.profile\.openNotes=a;commitEditor\(\);persist\(\);render\(\)/);
 const close=app.slice(app.indexOf("case 'close-tab':"),app.indexOf("case 'close-tab':")+800);assert.doesNotMatch(close,/trashNote|purgeNote|state\.notes=|state\.notes\.splice/);
});
test('normal color defaults are independent, editable and reset without rewriting old notes',()=>{
 assert.match(app,/const defaults=\['#171717','#ffffff','#858585','#d8413b','#e98a39','#e7c846','#529b59','#48a8ba','#315fc4','#8052ba','#3f9fe0','#8a5a35'\]/);
 assert.match(app,/state\.profile\.colors9943=\{\.\.\.state\.profile\.colors9943,\[kind\]:list\};persist\(\)/);
 assert.match(app,/saveColors\(defaults\.slice\(\)\);picked=0;draw\(\)/);
});
test('build, offline cache and entrypoint agree',()=>{const r=JSON.parse(read('public/release.json'));assert.equal(r.build,'0.99.47-r1');assert.ok(read('public/sw.js').includes(r.build));assert.ok(read('public/index.html').includes('/_kundari/'+r.build+'/app.js'));});

test('sidebar uses one color grid and keeps searches in place',()=>{
 assert.match(app,/for\(const \[id,label\] of \[\['ink','Texto'\],\['highlight','Resaltador'\]\]/);
 assert.match(app,/pop\.querySelector\('\[data-replace\]'\)\.onclick/);
 assert.match(app,/const embedded=inline instanceof HTMLElement/);
 assert.match(css,/\.k9943-swatch\[title="#ffffff"\]\{border:1px solid #292929/);
});
test('academic styles have a persistent icon class and a horizontal semantic line',()=>{
 const code=app.slice(app.indexOf('const editorStyles9943='),app.indexOf('function mountFormat9939'));
 const a=JSON.parse(vm.runInNewContext(code+'\nJSON.stringify(editorStyles9943)'));
 for(const s of a.filter(x=>x.group==='academic')){assert.ok(s.icon);assert.equal(s.props['border-bottom-style'],'solid');assert.equal(s.props.color,s.props['border-bottom-color']);}
 assert.match(app,/block\.classList\.add\('k9944-acad-'/);
 assert.match(app,/safeClassNames\.add\(c\)/);
});
