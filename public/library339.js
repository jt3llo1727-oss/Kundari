// Library & Academic Experience: pure, backward-compatible helpers.
export const normalize339=value=>String(value??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
export function tags339(value){const values=Array.isArray(value)?value:String(value??'').split(/[,;\n]/);const result=[],seen=new Set();for(const item of values){const tag=String(item??'').trim().slice(0,40),key=normalize339(tag);if(key&&!seen.has(key)){seen.add(key);result.push(tag);}if(result.length>=12)break;}return result;}
export const splitWidth339=value=>Math.max(30,Math.min(70,Number(value)||55));
export function progress339(page,total){const n=Math.floor(Number(total));if(!Number.isFinite(n)||n<1)return null;const p=Math.max(1,Math.min(n,Math.floor(Number(page)||1)));return {page:p,total:n,percent:Math.round(p/n*100)};}
export function recent339(files,limit=3){return files.filter(f=>Number(f.library?.lastRead)>0).sort((a,b)=>b.library.lastRead-a.library.lastRead).slice(0,limit);}
export const match339=(value,query)=>normalize339(value).includes(normalize339(query));
