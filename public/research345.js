import {researchSources550} from './kairumi-research550.js';
// Export only the material the user actually selected; never invent speaker names or sources.
import {audioTime} from './audio-model.js';
const norm=x=>String(x??'').normalize('NFD').replace(/\p{M}/gu,'').toLocaleLowerCase('es');
export function filterSegments345(segments,query='',speaker='all'){
 const q=norm(query).trim();return segments.filter(s=>(speaker==='all'||(speaker==='unassigned'?!String(s.speaker||'').trim():speaker==='name:'+String(s.speaker||'').trim()))&&(!q||norm(`${s.text} ${s.speaker||''}`).includes(q)));
}
export function speakers345(segments){return [...new Set(segments.map(s=>String(s.speaker||'').trim()).filter(Boolean))].sort((a,b)=>a.localeCompare(b,'es'));}
export function renameSpeaker345(segments,from,to){const value=String(to??'').trim();if(value.length>100)throw Error('Máximo 100 caracteres.');return segments.map(s=>(String(s.speaker||'').trim()===from?{...s,speaker:value}:s));}
export function transcript345(segments,{times=true}={}){return segments.filter(s=>String(s.text||'').trim()).map(s=>`${times?'['+audioTime(s.start)+'] ':''}${s.speaker?s.speaker+': ':''}${s.text}`).join('\n');}
export const sources345=researchSources550;
export function researchText345(text,rows){const sources=sources345(rows);return String(text??'')+(sources.length?'\n\nResultados de búsqueda (no equivalen a verificación independiente):\n'+sources.map((s,i)=>`${i+1}. ${s.title}\n${s.url}${s.description?'\n'+s.description:''}`).join('\n\n'):'');}
