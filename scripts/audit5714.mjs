import {readdir,readFile,stat} from 'node:fs/promises';
import {gzipSync} from 'node:zlib';
import {cloudLimit575,cloudMax600} from '../supabase575.mjs';
const root=new URL('../public/',import.meta.url);
const names=(await readdir(root)).filter(n=>n.endsWith('.js'));
const files=await Promise.all(names.map(async name=>({name,bytes:(await stat(new URL(name,root))).size})));
const sizes=await Promise.all(['app.js','styles.css'].map(async name=>{const data=await readFile(new URL(name,root));return {name,bytes:data.length,gzipBytes:gzipSync(data).length};}));
console.log(JSON.stringify({release:'0.60.0',publicJavascriptModules:files.length,largestModules:files.sort((a,b)=>b.bytes-a.bytes).slice(0,10),sizes,pilotRequestLimitBytes:cloudLimit575,pilotConfigurableMaximumBytes:cloudMax600,notes:['Medición local de archivos; gzip es estimación, no medición de red.','Render, Supabase, IA y cobros requieren validación separada. No se consultaron servicios ni datos personales.']},null,2));
