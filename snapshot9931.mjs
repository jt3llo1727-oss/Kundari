// Private chunked storage for large snapshots. A single manifest in the existing
// row is the commit point. Never delete the currently published generation.
import {createHash,randomBytes} from 'node:crypto';
import {gzip,gunzip} from 'node:zlib';
import {promisify} from 'node:util';
const zip=promisify(gzip),unzip=promisify(gunzip);
export const snapshotMax9931=128*1024*1024,archiveMax9931=160*1024*1024;
const partSize=512*1024, maxParts=400;
const hash=b=>createHash('sha256').update(b).digest('hex');
const validHash=x=>typeof x==='string'&&/^[a-f0-9]{64}$/.test(x);
export function isManifest9931(v){return v?.format==='kundari-snapshot9931';}
export function createSnapshotChunks9931({readRoot,writeRoot,deleteRoot,parts}){
 async function readGeneration(name,m){if(!validHash(m.generation)||!validHash(m.sha256)||!Number.isInteger(m.parts)||m.parts<1||m.parts>maxParts||!Number.isSafeInteger(m.bytes)||m.bytes<1||m.bytes>archiveMax9931||!Number.isSafeInteger(m.compressedBytes)||m.compressedBytes<1||m.compressedBytes>maxParts*partSize)throw Error('Manifiesto de copia inválido.');
  const buffers=[];for(let i=0;i<m.parts;i+=4){const group=await Promise.all(Array.from({length:Math.min(4,m.parts-i)},(_,j)=>parts.read(name,m.generation,i+j)));for(const p of group){if(typeof p!=='string'||p.length>Math.ceil(partSize/3)*4||!/^[A-Za-z0-9+/]*={0,2}$/.test(p)||p.length%4)throw Error('Falta una parte de la copia.');buffers.push(Buffer.from(p,'base64'));}}
  const compressed=Buffer.concat(buffers);if(compressed.length!==m.compressedBytes||hash(compressed)!==m.sha256)throw Error('Huella de las partes incorrecta.');const plain=await unzip(compressed,{maxOutputLength:archiveMax9931});if(plain.length!==m.bytes)throw Error('Tamaño de la copia incorrecto.');return JSON.parse(plain.toString('utf8'));
 }
 return {
  async read(name){const first=await readRoot(name);if(!isManifest9931(first))return first;try{return await readGeneration(name,first);}catch(e){const latest=await readRoot(name);if(!isManifest9931(latest))return latest;if(latest.generation===first.generation)throw e;return readGeneration(name,latest);}},
  async write(name,value,metas){const previous=await readRoot(name),plain=Buffer.from(JSON.stringify(value));if(plain.length>archiveMax9931)throw Object.assign(Error('El archivo de revisiones supera el límite de nube.'),{status:413});const compressed=await zip(plain,{level:3}),generation=randomBytes(32).toString('hex'),count=Math.ceil(compressed.length/partSize);if(count>maxParts)throw Object.assign(Error('Copia demasiado grande.'),{status:413});
   for(let i=0;i<count;i+=4)await Promise.all(Array.from({length:Math.min(4,count-i)},(_,j)=>{const n=i+j;return parts.write(name,generation,n,compressed.subarray(n*partSize,(n+1)*partSize).toString('base64'));}));
   const manifest={format:'kundari-snapshot9931',generation,sha256:hash(compressed),parts:count,bytes:plain.length,compressedBytes:compressed.length,...(metas?{metas}: {})};
   // If the manifest write times out its outcome is unknown: do not remove parts.
   await writeRoot(name,manifest);
   // Preserve the previous generation for in-flight readers. A later successful write
   // removes abandoned staging rows as well. Cleanup failure cannot invalidate a commit.
   await parts.cleanup(name,[generation,...(isManifest9931(previous)?[previous.generation]:[])]).catch(()=>{});
  },
  async remove(name){await deleteRoot(name);await parts.cleanup(name,[]);}
 };
}
