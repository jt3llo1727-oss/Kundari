// Snapshot history is deliberately manual and bounded. A checksum detects corruption, not authenticity.
import {createHash} from 'node:crypto';
import {inspectBackup} from './public/reliability.js';
export const MAX_HISTORY=2, MAX_ARCHIVE_BYTES=160*1024*1024;
export function snapshotDigest(backup){inspectBackup(backup);const digest=createHash('sha256').update(JSON.stringify({state:backup.state,blobs:backup.blobs})).digest('hex');if(Object.hasOwn(backup,'integrity33')&&(backup.integrity33?.algorithm!=='SHA-256'||backup.integrity33?.digest!==digest))throw Error('La huella SHA-256 no coincide con el respaldo.');return digest;}
export function snapshotEntry(item){return {revision:item.revision,updated:item.updated,backup:item.backup};}
export function snapshotMeta(item){if(!item)return {revision:null,updated:null};return {revision:item.revision,updated:item.updated,digest:snapshotDigest(item.backup),summary:inspectBackup(item.backup)};}
export function archiveSnapshot(next,previous,{maxHistory=MAX_HISTORY,maxBytes=MAX_ARCHIVE_BYTES}={}){const history=[];let bytes=Buffer.byteLength(JSON.stringify(next));for(const row of previous?[previous,...(Array.isArray(previous.history)?previous.history:[])]:[]){if(history.length>=maxHistory)break;const entry=snapshotEntry(row),size=Buffer.byteLength(JSON.stringify(entry));if(bytes+size>maxBytes)break;history.push(entry);bytes+=size;}return {...next,history};}
export function availableRevisions(item){return item?[item,...(Array.isArray(item.history)?item.history:[])]:[];}
