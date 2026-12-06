[1mdiff --git a/snapshot9931.mjs b/snapshot9931.mjs[m
[1mindex 97c027b..d223518 100644[m
[1m--- a/snapshot9931.mjs[m
[1m+++ b/snapshot9931.mjs[m
[36m@@ -4,8 +4,8 @@[m [mimport {createHash,randomBytes} from 'node:crypto';[m
 import {gzip,gunzip} from 'node:zlib';[m
 import {promisify} from 'node:util';[m
 const zip=promisify(gzip),unzip=promisify(gunzip);[m
[31m-export const snapshotMax9931=64*1024*1024,archiveMax9931=80*1024*1024;[m
[31m-const partSize=512*1024, maxParts=200;[m
[32m+[m[32mexport const snapshotMax9931=128*1024*1024,archiveMax9931=160*1024*1024;[m
[32m+[m[32mconst partSize=512*1024, maxParts=400;[m
 const hash=b=>createHash('sha256').update(b).digest('hex');[m
 const validHash=x=>typeof x==='string'&&/^[a-f0-9]{64}$/.test(x);[m
 export function isManifest9931(v){return v?.format==='kundari-snapshot9931';}[m
