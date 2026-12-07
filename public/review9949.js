// Local, deliberately conservative editing suggestions. No network or automatic rewrites.
export function reviewText9949(text,{grammar=true,writing=true,dictionary=[]}={}){
 const value=String(text||''),result=[];
 const known=new Set(dictionary9949(dictionary).map(w=>String(w).normalize('NFC').toLocaleLowerCase('es')));
 const add=(m,replacement,message,type)=>{if(result.length>=100)return;result.push({offset:m.index,original:m[0],replacement,message,type});};
 if(grammar){
  for(const m of value.matchAll(/(?<![\p{L}\p{N}])([\p{L}]{2,})[ \t]+\1(?![\p{L}\p{N}])/giu)){
   if(known.has(m[1].normalize('NFC').toLocaleLowerCase('es')))continue;
   add(m,m[1],'Posible palabra repetida','grammar');
  }
  for(const m of value.matchAll(/[ \t]+[,;:](?!\d)/g))add(m,m[0].trim(),'Espacio antes del signo de puntuación','grammar');
 }
 if(writing){
  for(const m of value.matchAll(/(?<=\S) {2,}(?=\S)/g))add(m,' ','Espacios consecutivos','writing');
 }
 return result.sort((a,b)=>a.offset-b.offset).slice(0,100);
}
export function dictionary9949(words){
 return [...new Map((Array.isArray(words)?words:[]).map(x=>String(x).trim().normalize('NFC')).filter(x=>x&&x.length<=120).map(x=>[x.toLocaleLowerCase('es'),x])).values()].slice(0,300);
}
export function applyReview9949(node,issue){
 if(!node?.isConnected||typeof node.data!=='string'||!Number.isInteger(issue.offset)||issue.offset<0||node.data.slice(issue.offset,issue.offset+issue.original.length)!==issue.original)return false;
 node.replaceData(issue.offset,issue.original.length,issue.replacement);return true;
}
