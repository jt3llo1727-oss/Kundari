// Optional local Whisper CLI. Never sends audio to a remote transcription API.
import {spawn} from 'node:child_process';
import {mkdtemp,writeFile,readFile,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
const MAX=50*1024*1024;
const json=(res,status,data)=>{if(res.destroyed||res.writableEnded)return;res.writeHead(status,{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store','X-Content-Type-Options':'nosniff'});res.end(JSON.stringify(data));};
let busy=false;
export async function audioApi(req,res,path,{host='127.0.0.1',bin=process.env.KUNDARI_WHISPER_BIN,model=process.env.KUNDARI_WHISPER_MODEL||'base'}={}){
 if(!path.startsWith('/api/audio/'))return false;
 // Expose the engine only when the actual server is loopback-bound. Require same-origin requests.
 const local=['127.0.0.1','localhost','::1'].includes(host),origin=req.headers.origin,expected='http://'+req.headers.host;
 if(!local||! /^(?:127\.0\.0\.1|localhost|\[::1\])(?::\d{1,5})?$/.test(String(req.headers.host||''))||(origin&&origin!==expected)||req.headers['sec-fetch-site']==='cross-site'){json(res,403,{error:'Acceso local únicamente.'});return true;}
 if(path==='/api/audio/status'&&req.method==='GET'){json(res,200,{enabled:!!bin});return true;}
 if(path!=='/api/audio/transcribe'||req.method!=='POST'){json(res,404,{error:'Ruta no disponible.'});return true;}
 if(!bin){json(res,503,{error:'Motor Whisper no configurado.'});return true;}
 if(req.headers['x-kundari-audio']!=='1'||req.headers['content-type']!=='application/octet-stream'){json(res,403,{error:'Solicitud no válida.'});return true;}
 const len=Number(req.headers['content-length']);if(!Number.isSafeInteger(len)||len<1||len>MAX){json(res,413,{error:'El archivo debe medir entre 1 byte y 50 MB.'});return true;}
 if(busy){json(res,409,{error:'Ya hay una transcripción en curso.'});return true;}
 const language=req.headers['x-kundari-language'],lang=['es','en'].includes(language)?language:null,ext=String(req.headers['x-kundari-format']||'').toLowerCase();let dir,child,timeout;busy=true;
 const kill=()=>{if(child&&!child.killed)child.kill('SIGKILL');};res.on('close',kill);
 try{const chunks=[];let n=0;for await(const chunk of req){n+=chunk.length;if(n>MAX)throw Error('Archivo demasiado grande.');chunks.push(chunk);}if(n!==len||res.destroyed)throw Error('Transferencia cancelada.');dir=await mkdtemp(join(tmpdir(),'kundari-audio-'));const file=join(dir,'audio.'+(['mp3','wav','m4a','ogg','webm','aac','flac','mp4'].includes(ext)?ext:'bin'));await writeFile(file,Buffer.concat(chunks),{mode:0o600});if(res.destroyed)throw Error('Transferencia cancelada.');
 await new Promise((ok,no)=>{const args=[file,'--model',model,'--output_dir',dir,'--output_format','json','--fp16','False','--task','transcribe',...(lang?['--language',lang]:[])];child=spawn(bin,args,{shell:false,stdio:['ignore','ignore','ignore']});timeout=setTimeout(()=>{kill();no(Error('Tiempo máximo de procesamiento (30 minutos).'));},1800000);child.once('error',()=>no(Error('No se pudo ejecutar Whisper. Comprueba la instalación y ruta.')));child.once('close',code=>code===0?ok():no(Error('Whisper no pudo procesar el audio. Comprueba el modelo, FFmpeg y el formato.')));});
 const data=JSON.parse(await readFile(join(dir,'audio.json'),'utf8'));const segments=(Array.isArray(data.segments)?data.segments:[]).slice(0,10000).map(x=>({start:Number(x.start),end:Number(x.end),text:String(x.text||'').trim().slice(0,10000)})).filter(x=>Number.isFinite(x.start)&&Number.isFinite(x.end)&&x.start>=0&&x.end>x.start&&x.text);json(res,200,{segments});
 }catch(e){json(res,500,{error:e.message||'Error de transcripción.'});}finally{clearTimeout(timeout);res.off('close',kill);if(dir)await rm(dir,{recursive:true,force:true}).catch(()=>{});busy=false;}return true;
}
