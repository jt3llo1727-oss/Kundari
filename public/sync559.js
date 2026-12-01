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
 return 'review';
}
export function syncKey559(email){return 'kundari.sync559.'+encodeURIComponent(String(email||'').trim().toLowerCase());}
export function readSync559(storage,email){try{return JSON.parse(storage.getItem(syncKey559(email))||'null');}catch{return null;}}
export function saveSync559(storage,email,local,remote){if(!digestOK(local)||!digestOK(remote?.revision)||!digestOK(remote?.digest)||local!==remote.digest)return false;try{storage.setItem(syncKey559(email),JSON.stringify({local,revision:remote.revision,remote:remote.digest}));return true;}catch{return false;}}
export function syncMessage559(decision){return ({legacy:'La copia antigua no puede verificarse. Desde el dispositivo que conserva los apuntes, envía una nueva copia de forma deliberada. No se reemplazó nada.',first:'No hay copia remota. Puedes enviar tu copia local.',same:'Tus datos coinciden con la copia del servidor.',review:'No hay una base común comprobada. Compara ambas copias; elige manualmente qué conservar.',conflict:'Hay cambios en ambos dispositivos. No se reemplazó nada. Exporta ambos respaldos antes de elegir una revisión.',push:'Solo cambió la copia local desde la última comprobación. Puedes enviarla.',pull:'Solo cambió la copia remota desde la última comprobación. Puedes recuperarla con un respaldo local.'})[decision]||'No se pudo comparar.';}

// A count check is only a conservative preliminary gate, not proof that two copies match.
export function legacyMigrationAllowed577(local,remote){const keys=['notes','files','audio','trash','folders','cards','tasks'];return !!local&&!!remote&&keys.every(k=>Number.isSafeInteger(local[k])&&Number.isSafeInteger(remote[k])&&remote[k]>=0&&local[k]>=remote[k]);}
