// Research results are snippets, never evidence of full-page verification.
export function researchQuery550(question,override=''){
 const q=String(override||'').trim()||String(question||'').trim();
 if(!q||q.length>400)throw Error('Escribe una consulta web de 1 a 400 caracteres.');
 return q;
}
export function researchSources550(rows){
 const seen=new Set(),out=[];
 for(const x of Array.isArray(rows)?rows.slice(0,30):[]){
  try{const u=new URL(x.url);if(!['https:','http:'].includes(u.protocol)||u.username||u.password||u.href.length>2000)continue;u.hash='';if(seen.has(u.href))continue;seen.add(u.href);out.push({url:u.href,title:String(x.title||u.hostname).trim().slice(0,250)||u.hostname,description:String(x.description||'').replace(/<[^>]*>/g,' ').trim().slice(0,1000)});if(out.length===6)break;}catch{}
 }
 return out;
}
export function references550(rows,{query='',retrievedAt=''}={}){
 const sources=researchSources550(rows);if(!sources.length)return '';
 const date=typeof retrievedAt==='string'&&/^\d{4}-\d{2}-\d{2}T/.test(retrievedAt)&&Number.isFinite(Date.parse(retrievedAt))?retrievedAt.slice(0,10):'';
 return ['## Referencias web','Resultados de búsqueda: fragmentos, no lectura del texto completo ni verificación independiente.',...(query?['Consulta: '+String(query).slice(0,400)]:[]),...(date?['Fecha de consulta: '+date]:[]),...sources.map((s,i)=>`${i+1}. ${s.title} (${new URL(s.url).hostname})\n${s.url}`)].join('\n\n');
}
export function researchMaterial550(message){
 const text=String(message?.content||'');const refs=references550(message?.sources,{query:message?.researchQuery,retrievedAt:message?.researchDate});
 if(!refs)return text;
 // Keep references intact within the editor's existing 12 000 character limit.
 const max=12000-refs.length-2;if(max<0)throw Error('Las referencias superan el límite del documento.');
 return (text.length>max?text.slice(0,Math.max(0,max-60))+'\n\n[Respuesta abreviada para conservar las referencias.]':text)+'\n\n'+refs;
}
export function citationAudit550(text,rows){
 const count=researchSources550(rows).length;const ids=[...new Set([...String(text||'').matchAll(/\[(\d{1,3})\]/g)].map(m=>Number(m[1])))];
 return {cited:ids.filter(n=>n>=1&&n<=count),invalid:ids.filter(n=>n<1||n>count)};
}
