import {validEpisode} from './audio-learning-model.js';
// Non-destructive note recovery and backup preflight. Keep the existing schema version.
export function trashEntries(state){return Array.isArray(state.trash)?state.trash:[];}
export function trashNote(state,id,now=Date.now()){
 const index=state.notes.findIndex(n=>n.id===id);if(index<0)return false;
 const list=trashEntries(state);if(list.some(e=>e.note.id===id))return false;
 state.trash=list;const [note]=state.notes.splice(index,1);list.push({note,deletedAt:now});return true;
}
export function recoverNote(state,id){const list=trashEntries(state),index=list.findIndex(e=>e.note.id===id);if(index<0||state.notes.some(n=>n.id===id))return false;const [{note}]=list.splice(index,1);if(note.folder&&!state.folders.some(f=>f.id===note.folder))note.folder='';state.notes.push(note);return true;}
export function purgeNote(state,id){const list=trashEntries(state),index=list.findIndex(e=>e.note.id===id);if(index<0)return false;list.splice(index,1);return true;}
const record=x=>!!x&&typeof x==='object'&&!Array.isArray(x);
const string=x=>typeof x==='string';
const identified=x=>record(x)&&string(x.id)&&x.id.length>0;
const noteOK=n=>identified(n)&&string(n.title)&&string(n.html);
const unique=(items)=>new Set(items.map(x=>x.id)).size===items.length;
export function stateOK(s){
 if(!record(s)||s.version!==1||!record(s.profile)||!['folders','notes','tasks','cards','files','audio'].every(k=>Array.isArray(s[k])))return false;
 if(!s.notes.every(noteOK)||!s.folders.every(x=>identified(x)&&string(x.name))||!s.tasks.every(x=>identified(x)&&string(x.title))||!s.cards.every(x=>identified(x)&&string(x.front)&&string(x.back))||![...s.files,...s.audio].every(identified))return false;
 if(s.learning!==undefined){const l=s.learning;if(!record(l)||!['references','maps','occlusions'].every(k=>Array.isArray(l[k])&&l[k].every(x=>identified(x)&&string(x.title))&&unique(l[k])))return false;
 if(l.references.length>1000||l.maps.length>100||l.occlusions.length>30)return false;
 if(!l.references.every(r=>['authors','year','journal','doi','url','notes','folder','noteId'].every(k=>string(r[k]))))return false;
 if(!l.maps.every(m=>Array.isArray(m.nodes)&&m.nodes.length>0&&m.nodes.length<=60&&m.nodes.every(n=>identified(n)&&string(n.label)&&string(n.parent))&&unique(m.nodes)&&m.nodes.every(n=>{const seen=new Set([n.id]);let p=n.parent;while(p){if(seen.has(p))return false;seen.add(p);const parent=m.nodes.find(x=>x.id===p);if(!parent)return false;p=parent.parent;}return true;})))return false;
 if(!l.occlusions.every(o=>string(o.image)&&/^data:image\/(png|jpeg|webp);base64,/.test(o.image)&&o.image.length<2800000&&dataURLValid(o.image)&&Array.isArray(o.masks)&&o.masks.length<=100&&o.masks.every(m=>identified(m)&&string(m.label)&&['x','y','w','h'].every(k=>Number.isFinite(m[k])&&m[k]>=0&&m[k]<=100)&&m.x+m.w<=100.00001&&m.y+m.h<=100.00001)&&unique(o.masks)))return false;
 }
 if(s.audioLearning!==undefined&&(!Array.isArray(s.audioLearning)||s.audioLearning.length>100||!s.audioLearning.every(validEpisode)||!unique(s.audioLearning)))return false;
 if(s.workspaceItems!==undefined&&(!Array.isArray(s.workspaceItems)||!s.workspaceItems.every(x=>identified(x)&&string(x.title)&&['todo','doing','done'].includes(x.status))||!unique(s.workspaceItems)))return false;
 if(s.routines27!==undefined){const r=s.routines27;if(!record(r)||!Array.isArray(r.items)||r.items.length>5000||!r.items.every(x=>identified(x)&&string(x.title)&&(x.time===''||/^([01]\d|2[0-3]):[0-5]\d$/.test(x.time))&&Array.isArray(x.days)&&x.days.length>0&&x.days.every(d=>Number.isInteger(d)&&d>=0&&d<=6))||!unique(r.items)||!record(r.done)||!Object.values(r.done).every(x=>Array.isArray(x)&&x.every(string)))return false;}
 if(s.profile.openNotes!==undefined&&(!Array.isArray(s.profile.openNotes)||!s.profile.openNotes.every(string)))return false;
 if(s.trash!==undefined&&(!Array.isArray(s.trash)||!s.trash.every(x=>record(x)&&noteOK(x.note)&&Number.isFinite(x.deletedAt))))return false;
 return unique([...s.notes,...trashEntries(s).map(x=>x.note)])&&unique([...s.files,...s.audio])&&['folders','tasks','cards'].every(k=>unique(s[k]));
}
// FileReader creates standard base64 data URLs. Reject remote URLs and malformed padding.
export function dataURLValid(s){if(!string(s))return false;const comma=s.indexOf(',');if(comma<0||!/^data:[^,\r\n]*;base64$/.test(s.slice(0,comma)))return false;const payload=s.slice(comma+1);return payload.length%4===0&&/^[A-Za-z0-9+/]*={0,2}$/.test(payload);}
export function inspectBackup(b){
 if(!record(b)||!stateOK(b.state)||!record(b.blobs))throw Error('Respaldo de Kundari inválido o con registros duplicados.');
 const files=[...b.state.files,...b.state.audio];
 if(Object.keys(b.blobs).length!==files.length||files.some(f=>!Object.hasOwn(b.blobs,f.id)||!dataURLValid(b.blobs[f.id])))throw Error('El respaldo contiene archivos faltantes, adicionales o inválidos.');
 return {notes:b.state.notes.length,trash:trashEntries(b.state).length,folders:b.state.folders.length,cards:b.state.cards.length,tasks:b.state.tasks.length,files:b.state.files.length,audio:b.state.audio.length};
}
