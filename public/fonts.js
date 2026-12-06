// Editorial aliases only: font family names, files and authorship are not modified.
const entries=[
['Lux','Latín','Luz','Modernas','Arial','sans-serif'],
['Umbra','Latín','Sombra','Clásicas','Georgia','serif'],
['Memoria','Latín','Memoria','Académicas','Palatino','serif'],
['Stilus','Latín','Instrumento de escritura','Científicas','Courier New','monospace'],
['Sophia','Griego','Sabiduría','Clásicas','Garamond','serif'],
['Mneme','Griego','Memoria','Académicas','Times New Roman','serif'],
['Amatl','Náhuatl','Papel','Modernas','Verdana','sans-serif'],
['Citlalin','Náhuatl','Estrella','Creativas','Trebuchet MS','sans-serif'],
['Xochitl','Náhuatl','Flor','Manuscritas','Snell Roundhand','cursive'],
['Noxú','Mazateco','Flor','Clásicas','Baskerville','serif'],
['Én','Mazateco','Palabra o idioma','Modernas','Helvetica','sans-serif'],
['Astra','Latín','Astros','Modernas','Avenir','sans-serif'],
['Ratio','Latín','Razón','Académicas','Tahoma','sans-serif'],
['Noctis','Latín','De la noche','Góticas','Cloister Black','serif'],
['Calamus','Latín','Caña para escribir','Manuscritas','Apple Chancery','cursive'],
['Scriptum','Latín','Escrito','Manuscritas','Brush Script MT','cursive'],
['Logos','Griego','Palabra o discurso','Científicas','Menlo','monospace'],
['Chronos','Griego','Tiempo','Creativas','Copperplate','serif'],
['Eidos','Griego','Forma','Modernas','system-ui','sans-serif'],
['Pagina','Italiano','Página','Editoriales','Didot','serif'],
['Chiaro','Italiano','Claro','Académicas','Calibri','sans-serif'],
['Linea','Italiano','Línea','Modernas','Century Gothic','sans-serif'],
['Quaderno','Italiano','Cuaderno','Académicas','Cambria','serif'],
['Scripta','Latín','Escritos','Manuscritas','Bradley Hand','cursive'],
['Graphē','Griego','Escritura','Científicas','Consolas','monospace']
];
export const catalog=Object.freeze(entries.map(([name,language,meaning,category,family,fallback],i)=>Object.freeze({id:'f'+(i+1),name,language,meaning,category,family,fallback})));
export const categories=['Todas','Clásicas','Manuscritas','Modernas','Académicas','Góticas','Creativas','Científicas','Editoriales','Importadas'];
export const normalizeFontSearch=s=>String(s??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
export function validImportedFont(f){return !!f&&/^KundariLocal-[a-z0-9-]{1,80}$/i.test(f.id||'')&&typeof f.name==='string'&&f.name.length<=120&&typeof f.original==='string'&&f.original.length<=200&&typeof f.data==='string'&&f.data.length<=7000000&&/^data:application\/octet-stream;base64,[A-Za-z0-9+/=]+$/.test(f.data);}
export function allFonts(imported=[]){return [...catalog,...(Array.isArray(imported)?imported:[]).filter(validImportedFont).map(f=>({id:f.id,name:f.name,language:'Personal',meaning:'Fuente importada por ti',category:'Importadas',family:f.id,fallback:'sans-serif',original:f.original,imported:true}))];}
export function searchFonts(fonts,{query='',category='Todas',favorites=[],onlyFavorites=false}={}){const q=normalizeFontSearch(query);return fonts.filter(f=>(category==='Todas'||f.category===category)&&(!onlyFavorites||favorites.includes(f.id))&&normalizeFontSearch([f.name,f.language,f.meaning,f.family,f.original,f.category].join(' ')).includes(q));}
export function toggleFavorite(list,id){return list.includes(id)?list.filter(x=>x!==id):[...list,id];}
export function fontStack(f){return `${f.family}, ${f.fallback}`;}
export function isFontFile(bytes){const b=new Uint8Array(bytes);return b.length>=12&&((b[0]===0&&b[1]===1&&b[2]===0&&b[3]===0)||String.fromCharCode(...b.slice(0,4))==='OTTO'||['true','wOFF','wOF2'].includes(String.fromCharCode(...b.slice(0,4))));}
