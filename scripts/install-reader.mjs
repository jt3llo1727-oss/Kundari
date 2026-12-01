// Optional dependency: downloads PDF.js once, then copies distributable browser assets locally.
import {spawnSync} from 'node:child_process';
import {mkdir,cp,readFile,writeFile,access} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import {join} from 'node:path';
const root=fileURLToPath(new URL('../',import.meta.url));
const cmd=process.platform==='win32'?'npm.cmd':'npm';
const proc=spawnSync(cmd,['install','--no-save','--package-lock=false','--ignore-scripts','--omit=optional','pdfjs-dist@4.10.38'],{cwd:root,stdio:'inherit',shell:process.platform==='win32'});
if(proc.status!==0){console.error('No se pudo descargar PDF.js. El visor nativo de Kundari sigue disponible.');process.exit(1);}
const src=join(root,'node_modules','pdfjs-dist'),dst=join(root,'public','vendor','pdfjs');await mkdir(dst,{recursive:true});
for(const file of ['pdf.mjs','pdf.worker.mjs'])await cp(join(src,'legacy','build',file),join(dst,file));
for(const folder of ['cmaps','standard_fonts','wasm']){try{await access(join(src,folder));}catch{continue;}await cp(join(src,folder),join(dst,folder),{recursive:true});}
await cp(join(src,'LICENSE'),join(dst,'LICENSE'));await writeFile(join(dst,'VERSION.txt'),'PDF.js 4.10.38 · Apache-2.0\n');console.log('Lector instalado. Recarga Kundari. Los documentos permanecen en tu navegador.');
