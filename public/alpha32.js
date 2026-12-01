import {stateOK} from './reliability.js';
// Read-only integrity review. Missing links can be intentional (e.g. after deletion).
export function workspaceAudit(state){
 const valid=stateOK(state); if(!valid)return {valid:false,missingFolders:[],folderCycles:[],missingParents:[],staleTabs:[]};
 const folders=new Map(state.folders.map(f=>[f.id,f])); const notes=new Set(state.notes.map(n=>n.id));
 const missingFolders=state.notes.filter(n=>n.folder&&!folders.has(n.folder)).map(n=>n.title);
 const missingParents=state.folders.filter(f=>f.parentId&&!folders.has(f.parentId)).map(f=>f.name);
 const folderCycles=state.folders.filter(f=>{const seen=new Set([f.id]);let p=f.parentId;while(p&&folders.has(p)){if(seen.has(p))return true;seen.add(p);p=folders.get(p).parentId;}return false;}).map(f=>f.name);
 const staleTabs=(state.profile.openNotes||[]).filter(id=>!notes.has(id));
 return {valid,missingFolders,folderCycles,missingParents,staleTabs};
}
// Register handlers before issuing requests, abort explicitly on synchronous errors.
export function transactionResult(t,issue){return new Promise((resolve,reject)=>{
 let request,error;
 t.oncomplete=()=>resolve(request?.result);
 t.onabort=()=>reject(error||t.error||new Error('Transacción cancelada'));
 t.onerror=()=>{ /* IndexedDB aborts the transaction for unhandled request errors. */ };
 try{request=issue(t);}catch(e){error=e;try{t.abort();}catch{reject(e);}}
 });}
export function replaceRequests(t,state,blobs){
 const files=t.objectStore('blobs'),data=t.objectStore('data');
 files.clear();for(const [id,b] of blobs)files.put(b,id);data.delete('note-checkpoints');return data.put(state,'state');
}
