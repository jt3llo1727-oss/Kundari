import {databaseName569} from './scope569.js';
import {transactionResult,replaceRequests} from './alpha32.js';
import {nextCheckpoints} from './refinement305.js';
let db;
function openDB(){return db??=new Promise((ok,no)=>{const req=indexedDB.open(databaseName569(),1);req.onupgradeneeded=()=>{req.result.createObjectStore('data');req.result.createObjectStore('blobs');};let blocked=false;req.onblocked=()=>{blocked=true;no(Error("Cierra otras pestañas de Kundari y vuelve a abrir la aplicación."));};req.onsuccess=()=>{if(blocked){req.result.close();return;}req.result.onversionchange=()=>req.result.close();ok(req.result);};req.onerror=()=>no(req.error);});}
async function tx(store,mode,fn){const d=await openDB();return transactionResult(d.transaction(store,mode),t=>fn(t.objectStore(store)));}
// Revision and workspace are read and committed atomically, across tabs of this release.
const revisionKey563='workspace-revision-563';
let observed563,initialized563=false,writes563=Promise.resolve();
export class WorkspaceConflict563 extends Error{constructor(){super('Otra pestaña guardó cambios. Exporta una copia de esta pestaña antes de recargar.');this.name='WorkspaceConflict563';this.code='WORKSPACE_CONFLICT';}}
export async function load(){const d=await openDB();let x,revision;await transactionResult(d.transaction('data','readonly'),t=>{const store=t.objectStore('data'),r=store.get('state'),v=store.get(revisionKey563);r.onsuccess=()=>{x=r.result;};v.onsuccess=()=>{revision=v.result??null;};return r;});if(x!==undefined&&(!x||typeof x!=='object'))throw Error('El estado local no es válido. No se reemplazó ningún dato.');if(!initialized563){observed563=revision;initialized563=true;}return x;}
function guardedWrite563(stores,issue){const work=writes563.catch(()=>{}).then(async()=>{const d=await openDB();if(!initialized563)throw Error('Abre el espacio antes de guardar.');const next=globalThis.crypto?.randomUUID?.()||Date.now()+'-'+Math.random();await new Promise((ok,no)=>{const t=d.transaction(stores,'readwrite'),data=t.objectStore('data'),r=data.get(revisionKey563);let error;t.oncomplete=()=>{observed563=next;ok();};t.onabort=()=>no(error||t.error||Error('Guardado cancelado'));t.onerror=()=>{};r.onsuccess=()=>{try{if((r.result??null)!==observed563)throw new WorkspaceConflict563();issue(t);data.put(next,revisionKey563);}catch(e){error=e;t.abort();}};});});writes563=work;return work;}
export async function workspaceConflict563(){const latest=await tx('data','readonly',s=>s.get(revisionKey563));return initialized563&&(latest??null)!==observed563;}
export const save=x=>guardedWrite563(['data'],t=>t.objectStore('data').put(x,'state'));
export const putBlob=(id,b)=>tx('blobs','readwrite',s=>s.put(b,id));
export const getBlob=id=>tx('blobs','readonly',s=>s.get(id));
export const delBlob=id=>tx('blobs','readwrite',s=>s.delete(id));
export async function replaceAll(state,blobs){return guardedWrite563(['data','blobs'],t=>replaceRequests(t,state,blobs));}

export const noteCheckpoints=()=>tx('data','readonly',s=>s.get('note-checkpoints')).then(x=>x||[]);
export async function checkpointNotes(state,manual=false){const d=await openDB();return new Promise((ok,no)=>{const t=d.transaction('data','readwrite'),store=t.objectStore('data'),r=store.get('note-checkpoints');let written=false,error;r.onsuccess=()=>{try{const next=nextCheckpoints(r.result,state,{manual});if(next){store.put(next,'note-checkpoints');written=true;}}catch(e){error=e;t.abort();}};t.oncomplete=()=>ok(written);t.onerror=()=>no(error||t.error);t.onabort=()=>no(error||t.error||Error('Copia cancelada'));});}

// Read state and its referenced binary files at one committed point in time.
export async function readWorkspaceSnapshot(){
 const d=await openDB();let state;const entries=[];
 await transactionResult(d.transaction(['data','blobs'],'readonly'),t=>{
  const request=t.objectStore('data').get('state'),files=t.objectStore('blobs');
  request.onsuccess=()=>{try{state=request.result;if(!state||!Array.isArray(state.files)||!Array.isArray(state.audio))throw Error('No hay datos guardados válidos.');for(const item of [...state.files,...state.audio]){const r=files.get(item.id);r.onsuccess=()=>entries.push([item.id,r.result]);}}catch{t.abort();}};
  return request;
 });
 return {state,entries};
}
// Probe a reserved temporary key; the test leaves no stored record on success or abort.
export async function probeStorage33(){
 const d=await openDB();let matched=false;const key='kundari-diagnostic-probe-v33',value=globalThis.crypto?.randomUUID?.()||String(Math.random());const start=performance.now();
 await transactionResult(d.transaction('data','readwrite'),t=>{const store=t.objectStore('data');store.put(value,key);const r=store.get(key);r.onsuccess=()=>{matched=r.result===value;if(!matched)t.abort();};return store.delete(key);});
 if(!matched)throw Error('No se pudo verificar la escritura de prueba.');return Math.round(performance.now()-start);
}

// Commit file metadata and binary removal in the same transaction.
export async function saveWithDeletedBlobs(state,ids){return guardedWrite563(['data','blobs'],t=>{const files=t.objectStore('blobs');for(const id of ids)files.delete(id);return t.objectStore('data').put(state,'state');});}

// Preserve the complete previous workspace in the same transaction as the pull.
// It lives in the account-scoped database and survives later pulls.
export async function replaceWithRescue578(state,blobs,rescue){return guardedWrite563(['data','blobs'],t=>{const data=t.objectStore('data');if(rescue)data.put(rescue,'cloud-rescue578');replaceRequests(t,state,blobs);});}
export const cloudRescue578=()=>tx('data','readonly',s=>s.get('cloud-rescue578'));
