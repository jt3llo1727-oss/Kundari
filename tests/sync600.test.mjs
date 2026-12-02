import test from 'node:test';
import assert from 'node:assert/strict';
import {cloudLimitSupported600,snapshotSize600,snapshotLimitMessage600} from '../public/sync559.js';
test('600: el cliente acepta el piloto original y el ampliado, no otros límites',()=>{
 for(let n=1;n<=8;n++)assert.equal(cloudLimitSupported600(n*1048576),true);
 for(const n of [0,1,1048577,80*1048576,'8388608',undefined,NaN])assert.equal(cloudLimitSupported600(n),false);
});
test('600: preflight en bytes UTF-8 y mensaje de conservación local',()=>{
 const payload={note:'á😀'};const bytes=Buffer.byteLength(JSON.stringify(payload));
 assert.deepEqual(snapshotSize600(payload,bytes),{bytes,limit:bytes,fits:true});
 const result=snapshotSize600(payload,bytes-1);assert.equal(result.fits,false);assert.match(snapshotLimitMessage600(result),/Tus datos siguen en este dispositivo/);
 assert.throws(()=>snapshotSize600(payload,0));
});
