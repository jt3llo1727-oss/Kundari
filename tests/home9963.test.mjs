import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const app=readFileSync(new URL('../public/app.js',import.meta.url),'utf8'),css=readFileSync(new URL('../public/styles.css',import.meta.url),'utf8');
const fn=name=>app.split('\n').find(l=>l.startsWith('function '+name+'('));
test('home search is a real inline input, with all categories, and no sidebar duplicate',()=>{
 assert.match(fn('home'),/homeSearchMarkup9963/);assert.match(fn('adaptiveHome9913'),/homeSearchMarkup9963/);
 assert.match(fn('homeSearchMarkup9963'),/type="search"/);
 assert.doesNotMatch(fn('shell'),/Buscar todo|k62-sidebar-sun/);
 assert.doesNotMatch(fn('globalSearch'),/openDialog|showModal/);
 assert.match(fn('globalSearch'),/go\('home'\)/);
});
test('agenda result opens the matching date directly without dialog',()=>{
 assert.match(fn('searchTask335'),/searchAgendaTask9963=t;go\('agenda'\)/);
 assert.doesNotMatch(fn('searchTask335'),/openDialog/);
});
test('desktop floating launcher is restored without mobile duplication or hidden-state override',()=>{
 assert.match(css,/@media\(min-width:1101px\) and \(pointer:fine\)\{\s*body\[data-appearance\]\[data-theme\]:not\(\.printing\) #k216-launcher:not\(\[hidden\]\)/);
 assert.match(css,/@media\(max-width:1100px\),\(pointer:coarse\) and \(max-width:1400px\)\{\s*body\[data-appearance\]\[data-theme\]:not\(\.editor-focus\) #k216-launcher\{display:none!important\}/);
});
