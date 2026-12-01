import test from 'node:test';
import assert from 'node:assert/strict';
import {initial} from '../public/model.js';
// Transactional in-memory IndexedDB double. It serializes all requests, rolls back on abort,
// and shares a database between separate imports (representing different tabs).
function database563(){
 let stores={data:new Map(),blobs:new Map()},queue=Promise.resolve();
 const db={createObjectStore(){},close(){},transaction(names,mode){
  const t={error:null},ops=[];let aborted=false,draft,resolveQueue;
  const prior=queue;queue=new Promise(ok=>resolveQueue=ok);
  t.abort=()=>{aborted=true;};
  t.objectStore=name=>Object.fromEntries(['get','put','delete','clear'].map(op=>[op,(...args)=>{const r={};ops.push(()=>{const m=draft[name];if(op==='get')r.result=structuredClone(m.get(args[0]));else if(op==='put')m.set(args[1],structuredClone(args[0]));else if(op==='delete')m.delete(args[0]);else m.clear();r.onsuccess?.();});return r;}]));
  prior.then(()=>{draft={data:new Map(stores.data),blobs:new Map(stores.blobs)};try{for(let i=0;i<ops.length&&!aborted;i++)ops[i]();}catch(e){t.error=e;aborted=true;}if(aborted)t.onabort?.();else{if(mode==='readwrite')stores=draft;t.oncomplete?.();}resolveQueue();});return t;
 }};
 return {open(){const req={result:db};queueMicrotask(()=>req.onsuccess?.());return req;}};
}
test('a stale workspace cannot save, remove files or restore over another tab; diagnostic read does not reset revision',async()=>{
 globalThis.indexedDB=database563();
 const a=await import('../public/storage.js?tab=one'),b=await import('../public/storage.js?tab=two');
 assert.equal(await a.load(),undefined);assert.equal(await b.load(),undefined);
 const first=initial();first.profile.audit563='first';await a.save(first);await a.putBlob('keep',new Blob(['preserved']));
 assert.equal(await b.workspaceConflict563(),true);assert.equal((await b.load()).profile.audit563,'first');
 for(const write of [()=>b.save(initial()),()=>b.saveWithDeletedBlobs(initial(),['keep']),()=>b.replaceAll(initial(),[])])await assert.rejects(write,{code:'WORKSPACE_CONFLICT'});
 assert.equal(await (await a.getBlob('keep')).text(),'preserved');assert.equal((await a.load()).profile.audit563,'first');
 const next=initial();next.profile.audit563='second';await a.save(next);const c=await import('../public/storage.js?tab=reloaded');await c.load();const third=initial();third.profile.audit563='third';await c.save(third);assert.equal((await c.load()).profile.audit563,'third');assert.equal(await a.workspaceConflict563(),true);
});
test('concurrent writes from one tab serialize without false conflict',async()=>{globalThis.indexedDB=database563();const a=await import('../public/storage.js?tab=serialized');await a.load();const x=initial(),y=initial();x.profile.audit563='one';y.profile.audit563='two';await Promise.all([a.save(x),a.save(y)]);assert.equal((await a.load()).profile.audit563,'two');assert.equal(await a.workspaceConflict563(),false);});
test('local exports without a secure context require explicit consent, not a fabricated digest',async()=>{const {sealLocalExport563,verifyBackup33}=await import('../public/reliability33.js');const saved=Object.getOwnPropertyDescriptor(globalThis,'crypto');try{Object.defineProperty(globalThis,'crypto',{value:undefined,configurable:true});const backup={state:initial(),blobs:{}};assert.equal(await sealLocalExport563(backup),null);let asked=0;const out=await sealLocalExport563(backup,()=>{asked++;return true;});assert.equal(asked,1);assert.equal(out.integrity33,undefined);assert.equal((await verifyBackup33(out)).verified,false);}finally{if(saved)Object.defineProperty(globalThis,'crypto',saved);else delete globalThis.crypto;}});

test('569 separate database names isolate workspace, binary assets and legacy space',async()=>{const {setScope569}=await import('../public/scope569.js');const dbs=new Map();globalThis.indexedDB={open(name){if(!dbs.has(name))dbs.set(name,database563());return dbs.get(name).open();}};setScope569('local');const g=await import('../public/storage.js?tab=legacy569');await g.load();const guest=initial();guest.profile.audit563='legacy';await g.save(guest);await g.putBlob('same',new Blob(['legacy']));setScope569('account:a');const a=await import('../public/storage.js?tab=a569');assert.equal(await a.load(),undefined);const x=initial();x.profile.audit563='alice';await a.save(x);await a.putBlob('same',new Blob(['alice']));setScope569('account:b');const b=await import('../public/storage.js?tab=b569');assert.equal(await b.load(),undefined);assert.equal(await b.getBlob('same'),undefined);const y=initial();y.profile.audit563='bob';await b.save(y);await b.putBlob('same',new Blob(['bob']));assert.equal((await a.load()).profile.audit563,'alice');assert.equal(await (await a.getBlob('same')).text(),'alice');assert.equal(await (await g.getBlob('same')).text(),'legacy');assert.equal((await b.load()).profile.audit563,'bob');setScope569('local');});
