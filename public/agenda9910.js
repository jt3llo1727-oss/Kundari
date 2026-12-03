import {validDay} from './academic-model.js';
const colors=Object.freeze({personal:'#9477B0','académica':'#588BC5',salud:'#BE6262',hogar:'#C48F64',finanzas:'#619878',proyecto:'#B39558'});
const safeColor=v=>typeof v==='string'&&/^#[0-9a-f]{6}$/i.test(v)?v:null;
export function marker9910(t,folders=[]){const subject=folders.find(f=>f.id===t.subject);if(subject)return {label:subject.name||'Materia',color:safeColor(subject.bookCover?.color)||safeColor(subject.color)||safeColor(subject.personalCover?.color)||safeColor(subject.design326?.color)||'#588BC5'};const label=String(t.marker9910||'Personal').slice(0,60);return {label,color:safeColor(t.markerColor9910)||colors[label.toLowerCase()]||'#9477B0'};}
export function planned9910(state,day){return state.tasks.filter(t=>Array.isArray(t.routineDays9910)&&t.routineDays9910.includes(day)).sort((a,b)=>(a.time||'99:99').localeCompare(b.time||'99:99'));}
export function planTask9910(state,id,day){const t=state.tasks.find(x=>x.id===id);if(!t||!validDay(day))return false;t.routineDays9910=[...new Set([...(Array.isArray(t.routineDays9910)?t.routineDays9910:[]),day])];return true;}
export function unplanTask9910(state,id,day){const t=state.tasks.find(x=>x.id===id);if(!t||!Array.isArray(t.routineDays9910))return false;t.routineDays9910=t.routineDays9910.filter(d=>d!==day);return true;}
