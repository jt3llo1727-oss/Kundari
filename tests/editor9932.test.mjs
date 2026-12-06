import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const source=readFileSync(new URL('../public/app.js',import.meta.url),'utf8');
const css=readFileSync(new URL('../public/styles.css',import.meta.url),'utf8');
const editor=source.slice(source.indexOf('function mountEditorial9932(){'),source.indexOf('\nfunction ',source.indexOf('function mountEditorial9932(){')+1));
test('editorial ribbon mounted on actual editor without replacing document or toolbar controls',()=>{
 assert.match(source,/mountWorkspace9929\(\);mountEditorial9932\(\);mountHybrid9934\(\);restore9929\(\)/);
 assert.match(editor,/if\(!w\|\|!compact\|\|!tabs\|\|!ed\|\|w\.dataset\.editorial9932\)return/);
 assert.match(editor,/bar\.append\(control\)/);
 assert.match(editor,/tools\.replaceChildren\(favorite\)/);
 assert.doesNotMatch(editor,/ed\.innerHTML\s*=|state\.notes\s*=/);
});
test('text, handwriting and selection use existing real operations',()=>{
 assert.match(editor,/drawDialog\(\)/);
 assert.match(editor,/restoreSelection\(\)/);
 assert.match(editor,/range\.selectNodeContents\(target\)/);
 assert.match(editor,/\.closest\('\[contenteditable=false\]'\)/);
 assert.match(editor,/execFormat\('formatBlock',e\.target\.value\)/);
});
test('inspector exposes editor commands and preserves previous shortcuts',()=>{
 for(const action of ['page-config','k315-background','ae-inspect9929','paper-auto9930','doc39-paragraph','k26-favorites'])assert.ok(editor.includes(action),action);
 assert.match(editor,/for\(const b of items\)if\(!used\.has\(b\)\)list\.append\(b\)/);
 assert.match(editor,/data-k281-proxy="font-format"/);
});
test('editor scoping and theme responsive controls',()=>{
 assert.match(css,/data-editorial9932=true/);
 assert.match(css,/background:var\(--accent\)!important;color:var\(--accentText,#fff\)!important/);
 assert.match(css,/data-editorial9932=true\].*k533-tabs.*min-height:44px/);
 assert.match(css,/prefers-reduced-motion:no-preference/);
});
test('release and offline cache share the same version',()=>{
 const release=JSON.parse(readFileSync(new URL('../public/release.json',import.meta.url),'utf8'));
 const html=readFileSync(new URL('../public/index.html',import.meta.url),'utf8');
 const sw=readFileSync(new URL('../public/sw.js',import.meta.url),'utf8');
 assert.equal(release.version,'0.99.36');
 assert.ok(html.includes('/_kundari/'+release.build+'/app.js'));
 assert.ok(sw.includes('kundari-'+release.version+'-release'));
 assert.match(sw,/!p\.startsWith\('assets\/mascotas\/'\)/);
});

test('advanced ribbon keeps the original wired controls instead of creating copies',()=>{
 assert.match(editor,/advanced\.hidden=true/);
 assert.match(editor,/group\.append\(heading,\.\.\.controls\)/);
 assert.match(editor,/toggle\.setAttribute\('aria-expanded',String\(on\)\)/);
 assert.match(editor,/if\(e\.key==='Escape'\)/);
});
test('the icon remains positioned and active background uses a contrasting ink token',()=>{
 assert.match(css,/span\.kr-ai-mark\{\s*display:inline-grid!important;position:relative!important;width:18px!important/);
 assert.match(css,/color:var\(--k530-active-ink,var\(--white,#fff\)\)!important/);
 assert.match(editor,/existing\.startContainer\.nodeType===3/);
});
