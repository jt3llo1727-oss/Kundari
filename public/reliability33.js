// A checksum detects accidental changes, not authorship or tampering by an attacker.
import {inspectBackup} from './reliability.js';
const algorithm='SHA-256';
async function digest(b){
 if(!globalThis.crypto?.subtle)throw Error('La comprobación SHA-256 no está disponible en este navegador.');
 const bytes=new TextEncoder().encode(JSON.stringify({state:b.state,blobs:b.blobs}));
 return Array.from(new Uint8Array(await crypto.subtle.digest(algorithm,bytes)),v=>v.toString(16).padStart(2,'0')).join('');
}
export async function sealBackup(b){inspectBackup(b);return {...b,integrity33:{algorithm,digest:await digest(b)}};}
export async function verifyBackup33(b){const info=inspectBackup(b);if(!Object.hasOwn(b,'integrity33'))return {info,verified:false};const i=b.integrity33;if(i?.algorithm!==algorithm||typeof i.digest!=='string'||!/^[a-f0-9]{64}$/.test(i.digest))throw Error('La huella de integridad del respaldo no es válida.');if(await digest(b)!==i.digest)throw Error('El respaldo cambió desde su exportación. No se restauró ningún dato.');return {info,verified:true};}

// Only for an explicitly accepted local download. Cloud snapshots still require SHA-256.
export async function sealLocalExport563(b,acceptUnsealed=()=>false){
 inspectBackup(b);
 if(globalThis.crypto?.subtle)return sealBackup(b);
 if(!acceptUnsealed())return null;
 return {state:b.state,blobs:b.blobs};
}
