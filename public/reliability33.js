// A checksum detects accidental changes, not authorship or tampering by an attacker.
import {inspectBackup} from './reliability.js';
const algorithm='SHA-256';
export const checksumFormat576='canonical-v1';
export function backupPayload576(b,format){
 const payload={state:b.state,blobs:b.blobs};
 if(format===undefined)return JSON.stringify(payload);
 if(format!==checksumFormat576)throw Error('Formato de huella no admitido.');
 return JSON.stringify(payload,(_key,value)=>value&&typeof value==='object'&&!Array.isArray(value)?Object.fromEntries(Object.keys(value).sort().map(k=>[k,value[k]])):value);
}
export async function backupDigest576(b,format){
 if(!globalThis.crypto?.subtle)throw Error('La comprobación SHA-256 no está disponible en este navegador.');
 const bytes=new TextEncoder().encode(backupPayload576(b,format));
 return Array.from(new Uint8Array(await crypto.subtle.digest(algorithm,bytes)),v=>v.toString(16).padStart(2,'0')).join('');
}
export async function sealBackup(b){inspectBackup(b);return {...b,integrity33:{algorithm,format:checksumFormat576,digest:await backupDigest576(b,checksumFormat576)}};}
export async function verifyBackup33(b){const info=inspectBackup(b);if(!Object.hasOwn(b,'integrity33'))return {info,verified:false};const i=b.integrity33;if(i?.algorithm!==algorithm||typeof i.digest!=='string'||!/^[a-f0-9]{64}$/.test(i.digest))throw Error('La huella de integridad del respaldo no es válida.');if(await backupDigest576(b,i.format)!==i.digest)throw Error('El respaldo cambió desde su exportación. No se restauró ningún dato.');return {info,verified:true};}

// Only for an explicitly accepted local download. Cloud snapshots still require SHA-256.
export async function sealLocalExport563(b,acceptUnsealed=()=>false){
 inspectBackup(b);
 if(globalThis.crypto?.subtle)return sealBackup(b);
 if(!acceptUnsealed())return null;
 return {state:b.state,blobs:b.blobs};
}
