import test from 'node:test';import assert from 'node:assert/strict';import {webcrypto} from 'node:crypto';import {initial,makeNote} from '../public/model.js';import {sealBackup,verifyBackup33} from '../public/reliability33.js';
if(!globalThis.crypto)Object.defineProperty(globalThis,'crypto',{value:webcrypto});
const sample=()=>{const state=initial();state.notes.push(makeNote('Prueba'));state.files.push({id:'f',name:'lectura.txt'});return {state,blobs:{f:'data:text/plain;base64,YQ=='}};};
test('respaldo nuevo comprueba integridad tras serializar y recuperar',async()=>{const b=await sealBackup(sample());const {verified,info}=await verifyBackup33(JSON.parse(JSON.stringify(b)));assert.equal(verified,true);assert.equal(info.notes,1);assert.equal(info.files,1);});
test('una edición válida de texto invalida la huella',async()=>{const b=await sealBackup(sample());b.state.notes[0].html='<p>Cambio</p>';await assert.rejects(verifyBackup33(b),/cambió/);});
test('una modificación binaria válida invalida la huella',async()=>{const b=await sealBackup(sample());b.blobs.f='data:text/plain;base64,Yg==';await assert.rejects(verifyBackup33(b),/cambió/);});
test('respaldos antiguos siguen siendo compatibles sin prometer verificación de huella',async()=>{assert.equal((await verifyBackup33(sample())).verified,false);});
test('rechaza huella inválida y archivos faltantes',async()=>{const b=await sealBackup(sample());b.integrity33.digest='bad';await assert.rejects(verifyBackup33(b),/no es válida/);delete b.blobs.f;await assert.rejects(verifyBackup33(b),/faltantes/);});
