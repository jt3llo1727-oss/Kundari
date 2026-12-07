// Local editor tools: no account, network or storage migration.
export const designs9936=Object.freeze({
 line:{label:'Línea inferior',kind:'heading'},band:{label:'Banda suave',kind:'heading'},margin:{label:'Acento lateral',kind:'heading'},frame:{label:'Marco editorial',kind:'heading'},plain:{label:'Título limpio',kind:'heading'},
 important:{label:'Importante',kind:'box'},concept:{label:'Concepto clave',kind:'box'},example:{label:'Ejemplo',kind:'box'},question:{label:'Pregunta',kind:'box'},summary:{label:'Resumen',kind:'box'},
 tape:{label:'Etiqueta',kind:'decoration'},rule:{label:'Separador',kind:'decoration'}
});
const color=(v,f)=>/^#[0-9a-f]{6}$/i.test(v||'')?v:f;
const number=(v,min,max,f)=>v!==''&&v!=null&&Number.isFinite(Number(v))?Math.min(max,Math.max(min,Number(v))):f;
export function design9936(v={}){
 const style=Object.hasOwn(designs9936,v.style)?v.style:'line';
 return {style,title:String(v.title??'').slice(0,120),body:String(v.body??'').slice(0,4000),ink:color(v.ink,'#78364b'),bg:color(v.bg,'#f8e7ed'),edge:color(v.edge,'#c98ba0'),size:number(v.size,12,68,designs9936[style].kind==='heading'?30:18),radius:number(v.radius,0,32,10),align:['left','center','right'].includes(v.align)?v.align:'left',family:['serif','sans-serif','monospace'].includes(v.family)?v.family:/^KundariLocal-[a-z0-9-]{1,80}$/i.test(v.family||'')?v.family:'serif',italic:v.italic===true,level:['h2','h3','h4'].includes(v.level)?v.level:'h2'};
}
const escape=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
export function designHtml9936(raw){
 const v=design9936(raw),kind=designs9936[v.style].kind;
 const type='color:'+v.ink+';font-size:'+v.size+'px;font-family:'+v.family+';font-weight:700;font-style:'+(v.italic?'italic':'normal')+';text-align:'+v.align+';';
 const radius='border-radius:'+v.radius+'px;',bg='background-color:'+v.bg+';',edge='border-color:'+v.edge+';',pad='padding:10px 16px;';
 const style={line:'border-bottom-width:3px;border-bottom-style:solid;border-bottom-color:'+v.edge+';padding-bottom:6px;',band:bg+radius+pad,margin:'border-left-width:5px;border-left-style:solid;border-left-color:'+v.edge+';'+pad,frame:edge+'border-width:1px;border-style:solid;'+pad+radius,plain:''};
 const title=escape(v.title||designs9936[v.style].label);
 if(kind==='heading')return '<'+v.level+' style="'+type+style[v.style]+'">'+title+'</'+v.level+'>';
 if(v.style==='rule')return '<hr style="border-top-width:2px;border-top-style:solid;border-top-color:'+v.edge+';margin-top:18px;margin-bottom:18px;">';
 if(kind==='decoration')return '<p><span style="'+type+bg+radius+'padding:4px 12px;">'+title+'</span></p>';
 return '<div class="k9936-designed-box" style="'+bg+radius+'border-left-width:4px;border-left-style:solid;border-left-color:'+v.edge+';'+pad+'"><h3 style="'+type+'margin-top:0px;margin-bottom:8px;">'+title+'</h3><p style="color:'+v.ink+';">'+escape(v.body).replace(/\r?\n/g,'<br>')+'</p></div>';
}
export function presets9936(list){return (Array.isArray(list)?list:[]).slice(0,60).filter(x=>x&&typeof x.id==='string'&&/^[\w-]{1,100}$/.test(x.id)).map(x=>({id:x.id,name:String(x.name||'Mi diseño').slice(0,80),...design9936(x)}));}
export const searchKey9936=s=>String(s??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
export function matches9936(value,query){const q=searchKey9936(query);return !q||q.split(/\s+/).every(token=>searchKey9936(value).includes(token));}
// Literal, case-sensitive search within text nodes; never modify markup, URLs or interactive payloads.
export function offsets9936(value,query){const found=[];if(!query)return found;for(let i=value.indexOf(query);i>=0;i=value.indexOf(query,i+query.length))found.push(i);return found;}
export function findOffsets9943(value,query,{caseSensitive=true,wholeWord=false}={}){
 if(!query)return [];const escaped=String(query).replace(/[.*+?^${}()|[\]\\]/g,'\\$&');const re=new RegExp(escaped,caseSensitive?'gu':'giu');const out=[];const word=c=>!!c&&/[\p{L}\p{N}_]/u.test(c);
 for(const m of String(value).matchAll(re)){const i=m.index;if(wholeWord&&(word(value[i-1])||word(value[i+m[0].length])))continue;out.push(i);}
 return out;
}
export function textMatches9936(root,q,options){
 if(!q)return [];const walker=root.ownerDocument.createTreeWalker(root,4);const hits=[];
 for(let n=walker.nextNode();n;n=walker.nextNode()){const blocked=n.parentElement?.closest('[contenteditable=false],script,style,.k24-board,.k33-block,.k45-block,.k27-academic,.k216-block');if(blocked&&!(options?.includeReadOnlyRoot&&blocked===root))continue;for(const offset of findOffsets9943(n.data,q,options))hits.push({node:n,offset});if(hits.length>=10000)break;}return hits.slice(0,10000);
}
export function format9936(style){const keys=['color','font-family','font-size','font-weight','font-style','text-decoration','text-align','line-height','letter-spacing'];return Object.fromEntries(keys.map(k=>[k,style.getPropertyValue(k)]).filter(([,v])=>v));}
