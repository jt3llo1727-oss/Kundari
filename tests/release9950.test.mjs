import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync,existsSync} from 'node:fs';
import {spawnSync} from 'node:child_process';
import {createCloudAI650} from '../cloud-ai650.mjs';
const read=p=>readFileSync(new URL('../'+p,import.meta.url),'utf8');
test('0.99.47 module graph links, not just syntax; every static import exists and every named export resolves',()=>{
 const code=`import vm from 'node:vm';import {readFileSync} from 'node:fs';import {resolve,dirname} from 'node:path';const mods=new Map(),ctx=vm.createContext({});function load(path){if(!mods.has(path))mods.set(path,new vm.SourceTextModule(readFileSync(path,'utf8'),{identifier:path,context:ctx}));return mods.get(path);}await load(resolve('public/app.js')).link((name,ref)=>{if(!name.startsWith('.'))throw Error('External import '+name);return load(resolve(dirname(ref.identifier),name));});process.stdout.write(String(mods.size));`;
 const run=spawnSync(process.execPath,['--experimental-vm-modules','--input-type=module','-e',code],{cwd:new URL('../',import.meta.url),encoding:'utf8',timeout:20000});
 assert.equal(run.status,0,run.stderr);const count = run.stdout.trim().split(/\r?\n/).filter(line => /^\d+$/.test(line.trim())).map(Number).pop();
 assert.ok(count > 100, `Unexpected module count: ${JSON.stringify(run.stdout)}`);
});
test('compact editor header retains full-width category strip, document tab scroll, and lateral panel',()=>{
 const app=read('public/app.js'),css=read('public/styles.css');
 assert.match(app,/dock.prepend\(tabs\)/);assert.match(app,/k9950-document-row/);
 assert.match(css,/k9950-category-row\{[\s\S]*?grid-template-columns:repeat\(6,minmax\(0,1fr\)\) 40px!important/);
 assert.match(css,/k9950-document-row>\.k9943-doc-list\{[\s\S]*?overflow-x:auto!important/);
 assert.match(app,/side\.hidden=!expanded/);assert.match(app,/k9950-paragraph-grid/);
 assert.match(app,/k9950-ai-usage/);assert.match(app,/mountUsage9950\(\)/);
});
test('authenticated quota exposes only requesting account, daily reservation and history; no fabricated balances',async()=>{
 const id='a'.repeat(64),other='b'.repeat(64);let now=Date.parse('2026-12-06T12:00:00Z'),q={day:'2026-12-06',total:5,accounts:{[id]:2,[other]:3}};
 const store={readJSON:async()=>structuredClone(q),atomic:async(_,v)=>{q=structuredClone(v);}};
 const api=createCloudAI650({config:{key:'fixture',model:'fixture'},store,directory:'/tmp',now:()=>now});
 const get=async(account)=>{let out;await api({method:'GET'},null,'/api/account/kairumi/status',account,{send:(_,code,body)=>{assert.equal(code,200);out=body;}});return out.usage;};
 let result=await get({id,cloudAccess9950:true});assert.deepEqual(result,{used:2,limit:5,remaining:3,resetAt:Date.parse('2026-12-07T00:00:00Z'),available:true,kind:'attempts',completed:null,history:[]});
 assert.ok(!JSON.stringify(result).includes(other));now+=86400000;
 result=await get({id,cloudAccess9950:false});assert.equal(result.used,0);assert.equal(result.available,false);assert.deepEqual(result.history,[{day:'2026-12-06',used:2}]);assert.equal(q.total,5);
});
