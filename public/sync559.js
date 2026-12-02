// Compare a verified full snapshot to the last explicitly reconciled revision on this browser.
const digestOK=x=>typeof x==='string'&&/^[a-f0-9]{64}$/.test(x);
export function syncDecision559(local,remote,base){
 if(!digestOK(local)||!remote||typeof remote!=='object')throw Error('No se pudo comparar la copia local.');
 if(!remote.revision)return base? 'review':'first';
 if(remote.integrity==='legacy-unverified')return 'legacy';
 if(!digestOK(remote.digest)||!digestOK(remote.revision))throw Error('La revisión del servidor no es válida.');
 if(local===remote.digest)return 'same';
 if(!base||!digestOK(base.local)||!digestOK(base.revision)||!digestOK(base.remote))return 'review';
 const localChanged=local!==base.local,remoteChanged=remote.revision!==base.revision||remote.digest!==base.remote;
 if(localChanged&&remoteChanged)return 'conflict';
 if(localChanged)return 'push';
 if(remoteChanged)return 'pull';
 return 'same';
}
export function syncKey559(email){return 'kundari.sync559.'+encodeURIComponent(String(email||'').trim().toLowerCase());}
export function readSync559(storage,email){try{return JSON.parse(storage.getItem(syncKey559(email))||'null');}catch{return null;}}
export function saveSync559(storage,email,local,remote){if(!digestOK(local)||!digestOK(remote?.revision)||!digestOK(remote?.digest)||local!==remote.digest)return false;try{storage.setItem(syncKey559(email),JSON.stringify({local,revision:remote.revision,remote:remote.digest}));return true;}catch{return false;}}
export function syncMessage559(decision){return ({legacy:'La copia antigua no puede verificarse. Desde el dispositivo que conserva los apuntes, envía una nueva copia de forma deliberada. No se reemplazó nada.',first:'No hay copia remota. Puedes enviar tu copia local.',same:'Tus datos coinciden con la copia del servidor.',review:'No hay una base común comprobada. Compara ambas copias; elige manualmente qué conservar.',conflict:'Hay cambios en ambos dispositivos. No se reemplazó nada. Exporta ambos respaldos antes de elegir una revisión.',push:'Solo cambió la copia local desde la última comprobación. Puedes enviarla.',pull:'Solo cambió la copia remota desde la última comprobación. Puedes recuperarla con un respaldo local.'})[decision]||'No se pudo comparar.';}

// A count check is only a conservative preliminary gate, not proof that two copies match.
export function legacyMigrationAllowed577(local,remote){const keys=['notes','files','audio','trash','folders','cards','tasks'];return !!local&&!!remote&&keys.every(k=>Number.isSafeInteger(local[k])&&Number.isSafeInteger(remote[k])&&remote[k]>=0&&local[k]>=remote[k]);}

// Only the untouched official guide can be treated as a fresh device. Real notes,
// attachments and other workspace records always require a common verified base.
export function freshGuide578(s,guide,normalize=x=>x){
 if(!s||!guide||!Array.isArray(s.notes)||s.notes.length>1)return false;
 const empty=v=>v==null||v===false||(Array.isArray(v)?v.length===0:typeof v==='object'?Object.values(v).every(empty):false);
 if(!['folders','tasks','cards','files','audio','trash'].every(k=>empty(s[k])))return false;
 if(Object.entries(s).some(([k,v])=>!['version','profile','notes','folders','tasks','cards','files','audio','trash'].includes(k)&&!empty(v)))return false;
 if(s.notes.length===0)return true;
 const n=s.notes[0];return n.officialIntroduction===true&&n.title===guide.title&&!n.folder&&normalize(n.html)===normalize(guide.html)&&!n.favorite&&!n.ink&&!n.audioSource&&!n.sources?.length&&!n.blocks?.length;
}
// Record the verified remote revision and the exact local digest after sanitation.
// Only call this after verification and a successful atomic local replacement.
export function savePulled578(storage,email,local,remote){if(!digestOK(local)||!digestOK(remote?.revision)||!digestOK(remote?.digest))return false;try{storage.setItem(syncKey559(email),JSON.stringify({local,revision:remote.revision,remote:remote.digest}));return true;}catch{return false;}}

// Pilot capability negotiation: accept older and expanded limits, never the unrelated local 80 MiB limit.
export function cloudLimitSupported600(bytes){return Number.isSafeInteger(bytes)&&bytes>=1048576&&bytes<=8*1048576&&bytes%1048576===0;}
export function snapshotSize600(payload,limit){if(!Number.isSafeInteger(limit)||limit<=0)throw Error('No se conoce el límite de la copia.');const bytes=new TextEncoder().encode(JSON.stringify(payload)).byteLength;return {bytes,limit,fits:bytes<=limit};}
export function snapshotLimitMessage600({bytes,limit}){const mib=n=>(n/1048576).toFixed(2);return `La copia necesita ${mib(bytes)} MiB y el servidor admite ${mib(limit)} MiB. Tus datos siguen en este dispositivo; exporta un respaldo local. No se envió la copia.`;}
