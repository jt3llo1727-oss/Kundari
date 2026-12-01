const clamp=(v,min,max,def)=>Number.isFinite(Number(v))&&v!==null&&v!==''?Math.max(min,Math.min(max,Number(v))):def;
export function strokeAppearance(s={}){const high=s.kind==='highlight';return {width:clamp(s.width,1,40,high?22:4),opacity:clamp(s.opacity,.05,1,high?.32:1)};}
export function readingProgress(page,total){const t=Math.max(1,Math.floor(Number(total)||1)),p=Math.max(1,Math.min(t,Math.floor(Number(page)||1)));return {page:p,total:t,percent:Math.round(p/t*100)};}
export function readableText(items=[]){return items.map(x=>String(x.str||'')+(x.hasEOL?'\n':' ')).join('').trim();}
export function excerpt(text,page,id,created=Date.now()){const value=String(text||'').trim().slice(0,12000);return value?{id,page:Math.max(1,Math.floor(Number(page)||1)),text:value,kind:'excerpt',created}:null;}
export function annotationFilter(items,page,query='',onlyPage=false){const q=String(query).trim().toLocaleLowerCase('es');return items.filter(x=>(!onlyPage||Number(x.page)===Number(page))&&(!q||String(x.text||'').toLocaleLowerCase('es').includes(q)));}
