// Small, bounded local checkpoints. These are note recovery copies, not file backups.
export const CHECKPOINT_INTERVAL=300000;
export const CHECKPOINT_MAX=3;
export const CHECKPOINT_BYTES=6*1024*1024;
export function nextCheckpoints(previous,state,{now=Date.now(),manual=false}={}){
 const list=Array.isArray(previous)?previous.filter(x=>Number.isFinite(x?.at)&&Array.isArray(x.notes)).slice(0,CHECKPOINT_MAX):[];
 if(!manual&&list[0]&&now-list[0].at<CHECKPOINT_INTERVAL)return null;
 const notes=structuredClone(state.notes||[]);const size=new TextEncoder().encode(JSON.stringify(notes)).length;
 if(size>CHECKPOINT_BYTES)throw Error('Los apuntes superan el límite local de recuperación (6 MB). Exporta un respaldo completo.');
 return [{at:now,notes},...list].slice(0,CHECKPOINT_MAX);
}
export function recoveredCopy(source,folders,id,now=Date.now()){
 if(!source||typeof source.html!=='string'||typeof source.title!=='string'||!id)throw Error('Copia no válida.');
 const copy=structuredClone(source);copy.id=id;copy.title=source.title+' · Recuperado';copy.folder=folders.some(f=>f.id===source.folder)?source.folder:'';copy.updated=now;copy.favorite=false;delete copy.parentId;delete copy.notebookParent;delete copy.notebookRoot;delete copy.notebookSection;delete copy.wordVersions;return copy;
}
export function nearestPage(offset,starts){if(!starts.length)return 0;let best=0;for(let i=1;i<starts.length;i++)if(Math.abs(starts[i]-offset)<Math.abs(starts[best]-offset))best=i;return best;}
export function pageTarget(offset,starts,delta){return starts[Math.max(0,Math.min(starts.length-1,nearestPage(offset,starts)+delta))]??0;}
