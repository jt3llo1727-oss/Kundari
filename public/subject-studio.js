// Subject Studio: optional metadata, independent of existing notes and folder IDs.
export const subjectPalettes=Object.freeze([
 ['Borgoña','#ebd9dd','#782d40'],['Lavanda','#e9e0f3','#71578d'],['Salvia','#e1eadb','#536e4c'],['Rosa','#f3dfe8','#a65d7b'],['Azul','#dfe9f4','#45678f'],['Terracota','#f1e0d0','#a36539'],['Chocolate','#e8d9cb','#79533b'],['Gris','#e6e7ea','#525763']
]);
export const subjectColor=(v,fallback)=>typeof v==='string'&&/^#[a-f0-9]{6}$/i.test(v)?v:fallback;
export function subjectPrefs(raw){const r=raw&&typeof raw==='object'?raw:{};return {fontId:/^(?:f[0-9]+|KundariLocal-[a-z0-9-]{1,80})$/i.test(r.fontId||'')?r.fontId:'',description:typeof r.description==='string'?r.description.trim().slice(0,180):'',style:['editorial','minimal','classic'].includes(r.style)?r.style:'editorial',height:['auto','short','medium','tall'].includes(r.height)?r.height:'auto',emoji:typeof r.emoji==='string'?[...r.emoji.trim()].slice(0,16).join(''):'',logo:typeof r.logo==='string'&&r.logo.length<=1600000&&/^data:image\/(png|jpeg|webp);base64,[a-z0-9+/=]+$/i.test(r.logo)?r.logo:'',ink:subjectColor(r.ink,'#782d40')};}
