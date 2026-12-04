// Private chunked storage for large snapshots. A single manifest in the existing
// row is the commit point. Never delete the currently published generation.
import {createHash,randomBytes} from 'node:crypto';
import {createGzip,createGunzip} from 'node:zlib';
import {Readable} from 'node:stream';
import {jsonPieces,jsonBytes} from './json-stream9931.mjs';
import {StringDecoder} from 'node:string_decoder';
export const snapshotMax9931=96*1024*1024,archiveMax9931=100*1024*1024;
const partSize=512*1024, maxParts=200;
const validHash=x=>typeof x==='string'&&/^[a-f0-9]{64}$/.test(x);
export function isManifest9931(v){return v?.format==='kundari-snapshot9931';}
export function createSnapshotChunks9931({readRoot,writeRoot,deleteRoot,parts}){
 async function readGeneration(name,m){if(!validHash(m.generation)||!validHash(m.sha256)||!Number.isInteger(m.parts)||m.parts<1||m.parts>maxParts||!Number.isSafeInteger(m.bytes)||m.bytes<1||m.bytes>archiveMax9931||!Number.isSafeInteger(m.compressedBytes)||m.compressedBytes<1||m.compressedBytes>maxParts*partSize)throw Error('Manifiesto de copia inválido.');
  const digest=createHash('sha256');let compressedBytes=0,bytes=0;const decoder=new StringDecoder('utf8'),strings=[];
  async function* source(){for(let i=0;i<m.parts;i++){const p=await parts.read(name,m.generation,i);if(typeof p!=='string'||p.length>Math.ceil(partSize/3)*4||!/^[A-Za-z0-9+/]*={0,2}$/.test(p)||p.length%4)throw Error('Falta una parte de la copia.');const b=Buffer.from(p,'base64');compressedBytes+=b.length;if(compressedBytes>m.compressedBytes)throw Error('Tamaño comprimido incorrecto.');digest.update(b);yield b;}}
  const input=Readable.from(source(),{objectMode:false}),stream=createGunzip();input.on('error',e=>stream.destroy(e));input.pipe(stream);try{for await(const chunk of stream){bytes+=chunk.length;if(bytes>m.bytes||bytes>archiveMax9931)throw Error('Tamaño de la copia incorrecto.');strings.push(decoder.write(chunk));}}finally{input.destroy();stream.destroy();}
  if(compressedBytes!==m.compressedBytes||digest.digest('hex')!==m.sha256||bytes!==m.bytes)throw Error('Huella o tamaño de copia incorrecto.');strings.push(decoder.end());const plain=strings.join('');strings.length=0;return JSON.parse(plain);
 }
 return {
  async read(name){const first=await readRoot(name);if(!isManifest9931(first))return first;try{return await readGeneration(name,first);}catch(e){const latest=await readRoot(name);if(!isManifest9931(latest))return latest;if(latest.generation===first.generation)throw e;return readGeneration(name,latest);}},
  async write(name,value,metas){const previous=await readRoot(name),bytes=jsonBytes(value);if(bytes>archiveMax9931)throw Object.assign(Error('El archivo de revisiones supera el límite de nube.'),{status:413});const generation=randomBytes(32).toString('hex'),digest=createHash('sha256');let count=0,compressedBytes=0,pending=Buffer.alloc(0);
   const stream=Readable.from(jsonPieces(value),{objectMode:false}).pipe(createGzip({level:3}));
   async function flush(p){if(count>=maxParts)throw Object.assign(Error('Copia demasiado grande.'),{status:413});await parts.write(name,generation,count++,p.toString('base64'));}
   for await(const chunk of stream){digest.update(chunk);compressedBytes+=chunk.length;pending=Buffer.concat([pending,chunk]);while(pending.length>=partSize){await flush(pending.subarray(0,partSize));pending=pending.subarray(partSize);}}if(pending.length)await flush(pending);
   const manifest={format:'kundari-snapshot9931',generation,sha256:digest.digest('hex'),parts:count,bytes,compressedBytes,...(metas?{metas}: {})};
   // If the manifest write times out its outcome is unknown: do not remove parts.
   await writeRoot(name,manifest);
   // Preserve the previous generation for in-flight readers. A later successful write
   // removes abandoned staging rows as well. Cleanup failure cannot invalidate a commit.
   await parts.cleanup(name,[generation,...(isManifest9931(previous)?[previous.generation]:[])]).catch(()=>{});
  },
  async remove(name){await deleteRoot(name);await parts.cleanup(name,[]);}
 };
}
