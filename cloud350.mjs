import {jsonPieces,jsonBytes} from './json-stream9931.mjs';
// Snapshot history is deliberately manual and bounded. A checksum detects corruption, not authenticity.
import {createHash} from 'node:crypto';
import {inspectBackup} from './public/reliability.js';
import {backupPayload576} from './public/reliability33.js';
export const MAX_HISTORY=2, MAX_ARCHIVE_BYTES=160*1024*1024;
export function snapshotDigest(backup){inspectBackup(backup);const format=backup.integrity33?.format; if(format!==undefined)backupPayload576({state:{},blobs:{}},format); const h=createHash('sha256');for(const piece of jsonPieces({state:backup.state,blobs:backup.blobs},format!==undefined))h.update(piece);const digest=h.digest('hex');if(Object.hasOwn(backup,'integrity33')&&(backup.integrity33?.algorithm!=='SHA-256'||backup.integrity33?.digest!==digest))throw Error('La huella SHA-256 no coincide con el respaldo.');return digest;}
export function snapshotEntry(item){return {revision:item.revision,updated:item.updated,backup:item.backup};}
export function snapshotMeta(item){if(!item)return {revision:null,updated:null};return {revision:item.revision,updated:item.updated,digest:snapshotDigest(item.backup),summary:inspectBackup(item.backup)};}
// JSONB may reorder old, order-sensitive checksums. Never present those as verified.
export function pilotSnapshotMeta576(item){
 try{return snapshotMeta(item);}catch(e){if(!item||item.backup?.integrity33?.format!==undefined)throw e;
 const summary=inspectBackup(item.backup),i=item.backup.integrity33;
 if(i?.algorithm!=='SHA-256'||! /^[a-f0-9]{64}$/.test(i.digest))throw e;
 return {revision:item.revision,updated:item.updated,digest:null,summary,integrity:'legacy-unverified'};
 }
}
export function archiveSnapshot(next,previous,{maxHistory=MAX_HISTORY,maxBytes=MAX_ARCHIVE_BYTES}={}){const history=[];let bytes=jsonBytes(next);for(const row of previous?[previous,...(Array.isArray(previous.history)?previous.history:[])]:[]){if(history.length>=maxHistory)break;const entry=snapshotEntry(row),size=jsonBytes(entry);if(bytes+size>maxBytes)break;history.push(entry);bytes+=size;}return {...next,history};}
export function availableRevisions(item){return item?[item,...(Array.isArray(item.history)?item.history:[])]:[];}
