// Verified snapshots, conservative three-way merge. Missing records are never treated
// as deletions without an actual common base. Concurrent note edits retain both versions.
import {inspectBackup} from './reliability.js';
import {backupPayload576} from './reliability33.js';
const obj=x=>!!x&&typeof x==='object'&&!Array.isArray(x), clone=x=>x===undefined?undefined:structuredClone(x);
const canonical=x=>JSON.stringify(x,(_k,v)=>obj(v)?Object.fromEntries(Object.keys(v).sort().map(k=>[k,v[k]])):v);
const equal=(a,b)=>a===b||canonical(a)===canonical(b);
const keyed=x=>Array.isArray(x)&&x.every(v=>obj(v)&&typeof v.id==='string');
const index=(a=[])=>new Map(a.map(x=>[x.id,x]));
const keys=(...maps)=>[...new Set(maps.flatMap(m=>[...m.keys()]))];
function value(l,r,b,base){
 if(equal(l,r))return clone(l);
 if(base&&equal(l,b))return clone(r);
 if(base&&equal(r,b))return clone(l);
 if(l===undefined)return clone(r);if(r===undefined)return clone(l);
 if(obj(l)&&obj(r)){const result=Object.create(null);for(const k of new Set([...Object.keys(l),...Object.keys(r),...Object.keys(b||{})])){const v=value(l[k],r[k],b?.[k],base);if(v!==undefined)result[k]=v;}return result;}
 if(keyed(l)&&keyed(r)&&(!base||b===undefined||keyed(b))){const a=index(l),c=index(r),d=index(b||[]);return keys(a,c,d).map(k=>value(a.get(k),c.get(k),d.get(k),base)).filter(x=>x!==undefined);}
 // Non-keyed arrays are often ordered structures (pages, drawing paths, preferences).
 // Do not concatenate them blindly; preserve local choice and keep original snapshots.
 return clone(l);
}
const noteMap=s=>new Map([...s.notes.map(note=>[note.id,{note,active:true}]),...(s.trash||[]).map(x=>[x.note.id,{...x,active:false}])]);
const noteContent=n=>n&&Object.fromEntries(Object.entries(n.note).filter(([k])=>!['updated','favorite','folder','tags','lastOpened','lastViewed'].includes(k)));
async function conflictId(id,entry){const bytes=new TextEncoder().encode(canonical(entry));const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),b=>b.toString(16).padStart(2,'0')).join('');return `${id}-sync-${hash.slice(0,24)}`;}
export async function mergeSnapshots9931(local,remote,base=null){
 inspectBackup(local);inspectBackup(remote);if(base)inspectBackup(base);
 const L=local.state,R=remote.state,B=base?.state,hasBase=!!B;
 const state=Object.create(null);for(const k of new Set([...Object.keys(L),...Object.keys(R),...Object.keys(B||{})])){if(k==='notes'||k==='trash')continue;const v=value(L[k],R[k],B?.[k],hasBase);if(v!==undefined)state[k]=v;}state.notes=[];state.trash=[];
 const a=noteMap(L),c=noteMap(R),d=B?noteMap(B):new Map(),used=new Set(keys(a,c,d));let conflicts=0;
 function add(x){if(!x)return;const {active,...entry}=x;if(active)state.notes.push(entry.note);else state.trash.push(entry);}
 for(const id of keys(a,c,d)){
  const l=a.get(id),r=c.get(id),b=d.get(id);
  if(equal(l,r)){add(clone(l));continue;}
  if(hasBase&&equal(l,b)){add(clone(r));continue;}
  if(hasBase&&equal(r,b)){add(clone(l));continue;}
  if(!l||!r){add(clone(l||r));continue;}
  if(equal(noteContent(l),noteContent(r))){const merged=value(l,r,b,hasBase);merged.active=l.active||r.active;if(merged.active)delete merged.deletedAt;add(merged);continue;}
  // Edits to independent metadata can merge, but conflicting bodies/structures cannot.
  if(b&&equal(noteContent(l),noteContent(b))&&l.active===r.active){add(value(l,r,b,true));continue;}
  if(b&&equal(noteContent(r),noteContent(b))&&l.active===r.active){add(value(l,r,b,true));continue;}
  // Keep the remote revision at the original ID; local content survives as a copy.
  // Use a deterministic ID to avoid duplicate recovery copies after an interrupted sync.
  const original=clone(r),copy=clone(l);let cid=await conflictId(id,l);
  if(used.has(cid)){const prev=a.get(cid)||c.get(cid);const expected={...copy.note,id:cid,title:copy.note.title+' (copia de sincronización)'};if(!prev||!equal(prev.note,expected)){let n=2;while(used.has(cid+'-'+n))n++;cid+='-'+n;}else{add(original);continue;}}
  used.add(cid);copy.note.id=cid;copy.note.title+=' (copia de sincronización)';add(original);add(copy);conflicts++;
 }
 // Keep recoverable folders for any retained note if an edit conflicts with deletion.
 const folders=index(state.folders);for(const n of [...state.notes,...state.trash.map(x=>x.note)]){if(n.folder&&!folders.has(n.folder)){const f=L.folders.find(x=>x.id===n.folder)||R.folders.find(x=>x.id===n.folder);if(f){state.folders.push(clone(f));folders.set(f.id,f);}}}
 const blobs=Object.create(null);for(const f of [...state.files,...state.audio]){const id=f.id,l=local.blobs[id],r=remote.blobs[id],b=base?.blobs[id];if(l!==undefined&&r!==undefined&&l!==r&&(!hasBase||(l!==b&&r!==b)))throw Error('Un archivo adjunto tiene dos contenidos distintos con el mismo identificador. Se conservaron ambas bibliotecas.');const v=value(l,r,b,hasBase)??l??r;if(v===undefined)throw Error('Falta un adjunto al combinar; se conservaron ambas bibliotecas.');blobs[id]=v;}
 const merged={state,blobs};inspectBackup(merged);return {backup:merged,conflicts};
}
// Compare canonical content independent of the integrity field and key ordering.
export const sameSnapshot9931=(a,b)=>backupPayload576(a,'canonical-v1')===backupPayload576(b,'canonical-v1');
