import {stateOK} from './reliability.js';
export const uid=()=>globalThis.crypto?.randomUUID?.()||`${Date.now()}-${Math.random().toString(36).slice(2)}`;
export const dateKey=(d=new Date())=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;
export const makeNote=(title='Sin título',folder='')=>({id:uid(),title,folder,html:'',mode:'continuous',updated:Date.now(),favorite:false});
export const initial=()=>({version:1,profile:{name:'',role:'Estudiante',theme:'burgundy',pet:'Hurón',petName:'Kiremi',petMotion:'walk',petSize:96,personality:'Amigable',onboarded:false},folders:[],notes:[],tasks:[],cards:[],files:[],audio:[]});
export const filterNotes=(notes,q='',folder='',fav=false)=>notes.filter(n=>(!folder||n.folder===folder)&&(!fav||n.favorite)&&(`${n.title} ${n.html.replace(/<[^>]*>/g,' ')}`.toLowerCase().includes(q.toLowerCase()))).sort((a,b)=>b.updated-a.updated);
export function review(card,known,now=Date.now()){const days=known?Math.min(90,Math.max(1,(card.days||0)*2)):0;return {...card,days,due:now+(known?days*86400000:600000),reviews:(card.reviews||0)+1};}
export const dueCards=(cards,now=Date.now())=>cards.filter(c=>!c.due||c.due<=now);
export function validBackup(x){return stateOK(x);}
export const localOutline=(txt)=>txt.split(/\n+|(?<=[.!?])\s+/).map(x=>x.trim()).filter(Boolean).slice(0,12);
