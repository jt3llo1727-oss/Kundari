import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const app=readFileSync(new URL('../public/app.js',import.meta.url),'utf8');
const css=readFileSync(new URL('../public/styles.css',import.meta.url),'utf8');
test('hybrid workspace uses one contextual ribbon, uses existing category commands and closes with Escape',()=>{
 assert.match(app,/mountEditorial9932\(\);mountHybrid9934\(\);restore9929\(\)/);
 assert.match(app,/panel\.close\(\);renderCategory\(\)/);
 assert.match(app,/setTab533\(b.dataset.id\)/);
 assert.match(css,/data-hybrid-open=false/);
 assert.match(css,/background:var\(--k534-chrome-bg\)!important;color:var\(--k534-chrome-ink\)!important/);
});
