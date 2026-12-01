// Local, read-only search ranking. Entries are prepared by the UI; no network or mutation.
export const normalize335=value=>String(value??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
export function search335(entries,query='',type='all',limit=50){
 const tokens=normalize335(query).split(/\s+/).filter(Boolean).slice(0,15);
 return entries.filter(e=>type==='all'||e.type===type).map((e,index)=>{
 const title=normalize335(e.title),context=normalize335(e.context),body=normalize335(e.body),hay=[title,context,body].join(' ');
 if(!tokens.every(t=>hay.includes(t)))return null;
 const score=tokens.reduce((sum,t)=>sum+(title===t?20:title.startsWith(t)?12:title.includes(t)?8:context.includes(t)?4:1),0);
 return {e,index,score};
 }).filter(Boolean).sort((a,b)=>b.score-a.score||a.index-b.index).slice(0,limit).map(x=>x.e);
}
export function excerpt335(value,limit=170){return String(value??'').replace(/\s+/g,' ').trim().slice(0,limit);}
export function fileLabel335(file){const mime=String(file.type||'').toLowerCase(),ext=String(file.name||'').split('.').pop().toLowerCase();if(mime==='application/pdf'||ext==='pdf')return 'PDF';if(mime.startsWith('image/'))return 'Imagen';if(mime.startsWith('audio/'))return 'Audio';if(['doc','docx','odt','rtf'].includes(ext))return 'Documento';if(['ppt','pptx','odp'].includes(ext))return 'Presentación';if(['xls','xlsx','csv','ods'].includes(ext))return 'Tabla';if(['txt','md'].includes(ext)||mime.startsWith('text/'))return 'Texto';return 'Archivo';}
