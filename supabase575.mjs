import {availableRevisions,pilotSnapshotMeta576} from './cloud350.mjs';
import {createSnapshotChunks9931,isManifest9931} from './snapshot9931.mjs';
// Single-instance private pilot storage. Never import this module from public/.
import {basename,resolve,dirname} from 'node:path';
export const cloudLimit575=1024*1024; // backwards-compatible default until migration
export const cloudMax600=8*1024*1024;
export function cloudRequestLimit600(env=process.env){
 const raw=env.KUNDARI_SNAPSHOT_LIMIT_MIB??'1';
 if(!/^[1-8]$/.test(String(raw)))throw Error('KUNDARI_SNAPSHOT_LIMIT_MIB debe ser un entero entre 1 y 8.');
 return Number(raw)*cloudLimit575;
}
const failure=()=>Object.assign(Error('Almacenamiento del piloto no disponible. No se modificó el espacio local.'),{status:503});
const allowed=/^(?:[a-f0-9]{64}\.(?:account|snapshot)\.json|sessions573\.json|ai650-quota\.json|ai9939-budget\.json|pilot900\.json|collab9941\.json|finance950\.json)$/;
export function cloudConfig575(env=process.env){const url=env.SUPABASE_URL||'',secret=env.SUPABASE_SECRET_KEY||'';if(!/^https:\/\/[a-z0-9]{20}\.supabase\.co$/.test(url)||!/^sb_secret_[A-Za-z0-9_-]{20,200}$/.test(secret))throw Error('Configura SUPABASE_URL y una SUPABASE_SECRET_KEY de servidor (sb_secret_…).');return {url,secret};}
export function createCloudStore575({url,secret,root,fetcher=fetch,requestLimit=cloudLimit575,largeSync=false}){
 if(!Number.isSafeInteger(requestLimit)||requestLimit<cloudLimit575||requestLimit>cloudMax600)throw Error('Límite de copia inválido.');
 const directory=resolve(root),base=url+'/rest/v1/kundari_pilot575';
 function key(file){const name=basename(file);if(dirname(resolve(file))!==directory||!allowed.test(name))throw failure();return name;}
 async function call(query='',method='GET',payload,prefer,table=base){let r;try{r=await fetcher(table+query,{method,headers:{apikey:secret,Accept:'application/json',...(payload!==undefined?{'Content-Type':'application/json'}:{}),...(prefer?{Prefer:prefer}:{})},...(payload!==undefined?{body:JSON.stringify(payload)}:{}),redirect:'error',signal:AbortSignal.timeout(15000)});}catch{throw failure();}if(!r.ok){if(r.status===413)throw Object.assign(Error('La copia supera el tamaño permitido del piloto.'),{status:413});throw failure();}return r;}
 const readRoot=async name=>{const r=await call('?select=value&key=eq.'+encodeURIComponent(name)+'&limit=1');let rows;try{rows=await r.json();}catch{throw failure();}if(!Array.isArray(rows)||rows.length>1||rows.some(x=>!Object.hasOwn(x,'value')))throw failure();return rows[0]?.value??null;};
 const writeRoot=(name,value)=>call('?on_conflict=key','POST',{key:name,value},'resolution=merge-duplicates,return=minimal');
 const deleteRoot=name=>call('?key=eq.'+encodeURIComponent(name),'DELETE',undefined,'return=minimal');
 const partsTable=url+'/rest/v1/kundari_snapshot9931_parts';
 const selector=(name,generation)=>'owner_key=eq.'+encodeURIComponent(name)+(generation?'&generation=eq.'+encodeURIComponent(generation):'');
 const chunks=createSnapshotChunks9931({readRoot,writeRoot,deleteRoot,parts:{
  async read(name,generation,part){const r=await call('?select=payload&'+selector(name,generation)+'&part=eq.'+part+'&limit=1','GET',undefined,undefined,partsTable);const rows=await r.json();if(!Array.isArray(rows)||rows.length!==1)throw failure();return rows[0].payload;},
  async write(name,generation,part,payload){await call('?on_conflict=owner_key,generation,part','POST',{owner_key:name,generation,part,payload},'resolution=merge-duplicates,return=minimal',partsTable);},
  async cleanup(name,keep){const filter=keep.length?'&generation=not.in.('+keep.join(',')+')':'';await call('?'+selector(name)+filter,'DELETE',undefined,'return=minimal',partsTable);}
 }});
 const snapshot=name=>name.endsWith('.snapshot.json');
 return {
  async snapshotMetas(file){const name=key(file);if(!largeSync||!snapshot(name))return null;const root=await readRoot(name);if(!isManifest9931(root))return null;return Array.isArray(root.metas)&&root.metas.length>0?root.metas:null;},
  async readJSON(file){const name=key(file);if(snapshot(name)&&largeSync)return chunks.read(name);const value=await readRoot(name);if(isManifest9931(value))throw failure();return value;},
  async atomic(file,value){const name=key(file);if(snapshot(name)&&largeSync)return chunks.write(name,value,availableRevisions(value).map(pilotSnapshotMeta576));if(Buffer.byteLength(JSON.stringify(value))>3*requestLimit)throw Object.assign(Error('El registro supera la cuota del piloto.'),{status:413});await writeRoot(name,value);},
  async readdir(dir){if(resolve(dir)!==directory)throw failure();const r=await call('?select=key&order=key.asc&limit=100');let rows;try{rows=await r.json();}catch{throw failure();}if(!Array.isArray(rows)||rows.length>=100||rows.some(x=>typeof x.key!=='string'||!allowed.test(x.key)))throw failure();return rows.map(x=>x.key);},
  async rm(file){const name=key(file);if(snapshot(name)&&largeSync)return chunks.remove(name);await deleteRoot(name);}
 };
}
