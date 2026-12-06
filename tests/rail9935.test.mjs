import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const app=readFileSync(new URL('../public/app.js',import.meta.url),'utf8');
const css=readFileSync(new URL('../public/styles.css',import.meta.url),'utf8');
test('category rail moves original controls and uses profile variables',()=>{assert.match(app,/rail.append\(category\)/);assert.match(app,/w.append\(rail\)/);assert.match(css,/k9935-rail\{background:var\(--panel\);color:var\(--ink\)/);assert.match(css,/data-editor9935=true.*k281-ribbon\{display:flex!important/);});
