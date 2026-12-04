// Kundari Design System: shared local search and keyboard behavior. No network or state writes.
import {search335,normalize335} from './interface335.js';
export const searchLabels9945=Object.freeze({space:'Espacios',folder:'Carpetas',topic:'Temas',book:'Cuadernos',note:'Apuntes',file:'Documentos',audio:'Audio y transcripciones',task:'Agenda y pendientes',routine:'Rutinas',card:'Flashcards',tool:'Herramientas'});
export function groupedSearch9945(entries,query,type='all',limit=50){
 const ranked=search335(entries,query,type,limit), groups=new Map();
 for(const entry of ranked){if(!groups.has(entry.type))groups.set(entry.type,[]);groups.get(entry.type).push(entry);}
 return [...groups].map(([type,entries])=>({type,label:searchLabels9945[type]||type,entries}));
}
export function matches9945(value,query){return normalize335(query).split(/\s+/).filter(Boolean).every(t=>normalize335(value).includes(t));}
export function extraEntries9945(state,tools,routines=[]){
 return [...(state.cards||[]).filter(c=>c.id&&!c.demo362).map(c=>({id:c.id,type:'card',title:String(c.front||'Tarjeta').slice(0,120),body:String(c.back||''),context:String(c.subject||''),act:'search-card9945'})),...routines.filter(r=>r.id).map(r=>({id:r.id,type:'routine',title:r.title,context:[r.group9937,r.time||'Flexible'].filter(Boolean).join(' · '),act:'search-routine9945'})),...tools.map(t=>({id:t[0],type:'tool',title:t[1],context:'Herramienta de Kundari',act:'search-tool9945'}))];
}
export function moveFocus9945(index,length,key){if(length<1)return -1;return key==='Home'?0:key==='End'?length-1:key==='ArrowRight'?(index+1)%length:key==='ArrowLeft'?(index-1+length)%length:index;}
export function keyboardGroup9945(root,selector){if(!root||root.dataset.kdsKeyboard)return;root.dataset.kdsKeyboard='1';root.addEventListener('keydown',e=>{if(!['ArrowLeft','ArrowRight','Home','End'].includes(e.key))return;const buttons=[...root.querySelectorAll(selector)].filter(b=>!b.disabled&&!b.hidden&&b.getClientRects().length);const i=buttons.indexOf(e.target);if(i<0)return;e.preventDefault();buttons[moveFocus9945(i,buttons.length,e.key)]?.focus();});}
