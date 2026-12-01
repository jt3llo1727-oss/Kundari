import {cleanPersonal} from './kairumi-core.js';
// Local, non-destructive operations. Never activate imported memories automatically.
export function forkConversation(chat,index,id,now=Date.now()){
 if(!chat||!Array.isArray(chat.messages)||!Number.isInteger(index)||index<0||index>=chat.messages.length||chat.messages[index].role!=='assistant')throw Error('Selecciona una respuesta válida.');
 return {...structuredClone(chat),id,title:('Alternativa · '+chat.title).slice(0,100),messages:structuredClone(chat.messages.slice(0,index+1)),updated:now};
}
export function mergePersonalBackup(current,raw,uid){
 if(raw?.version!==1||!Array.isArray(raw.chats)||!Array.isArray(raw.memories)||raw.chats.length>60||raw.memories.length>150)throw Error('Respaldo de Kairumi inválido o fuera de límite.');
 const incoming=cleanPersonal(raw);
 if(incoming.chats.length!==raw.chats.length||incoming.memories.length!==raw.memories.length||raw.chats.some(c=>c.messages.length>100)||new Set(raw.chats.map(c=>c.id)).size!==raw.chats.length)throw Error('El respaldo contiene registros inválidos.');
 const next=structuredClone(current),ids=new Map(),used=new Set([...next.chats,...next.memories].map(x=>x.id));
 const fresh=()=>{const id=uid();if(typeof id!=='string'||!id||used.has(id))throw Error('No se pudo crear una identidad única.');used.add(id);return id;};
 let addedChats=0,addedMemories=0;
 for(const c of incoming.chats){const existing=next.chats.find(x=>x.id===c.id&&JSON.stringify(x)===JSON.stringify(c));if(existing){ids.set(c.id,existing.id);continue;}const id=fresh();ids.set(c.id,id);next.chats.push({...c,id});addedChats++;}
 for(const m of incoming.memories){if(!m.text.trim()||next.memories.some(x=>x.text.toLowerCase()===m.text.toLowerCase()))continue;next.memories.push({...m,id:fresh(),chatId:ids.get(m.chatId)||'',approved:false});addedMemories++;}
 if(next.chats.length>60||next.memories.length>150)throw Error('El respaldo excedería el límite local. Exporta y libera espacio antes de importar.');
 return {data:next,addedChats,addedMemories};
}
export function companionAnimation({reduced=false,blocked=false,quiet=false,mode='walk'}={}){return !reduced&&!blocked&&!quiet&&mode==='walk';}
