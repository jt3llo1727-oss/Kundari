// Explicit activation: download only when this command is invoked; no account or secret required.
import {spawn,spawnSync} from 'node:child_process';
import {existsSync} from 'node:fs';
import {setTimeout as delay} from 'node:timers/promises';
import {probe556,modelName556,defaultModel556} from '../activation556.mjs';
import {testChat556} from '../public/activation556.js';
const model=modelName556(process.env.KAIRUMI_MODEL||defaultModel556);
const port=Number(process.env.PORT||4173);if(!Number.isInteger(port)||port<1||port>65535)throw Error('PORT no válido');
const base=`http://127.0.0.1:${port}`;
let ownedOllama,app,stopping=false;
function stop(){if(stopping)return;stopping=true;app?.kill();ownedOllama?.kill();}
for(const signal of ['SIGINT','SIGTERM'])process.on(signal,()=>{stop();process.exitCode=130;});
const run=(bin,args,options={})=>new Promise((resolve,reject)=>{const p=spawn(bin,args,{stdio:'inherit',...options});p.once('error',reject);p.once('exit',(code,signal)=>code===0?resolve():reject(Error(`${bin} ${args[0]} terminó (${code??signal}).`)));});
async function main(){
 let status=await probe556(model);
 if(!status.installed){
 const mac='/Applications/Ollama.app/Contents/Resources/ollama';const cli=existsSync(mac)?mac:'ollama';
 if(spawnSync(cli,['--version'],{stdio:'ignore',timeout:6000}).error)throw Error('Instala Ollama desde https://ollama.com/download, ábrelo y vuelve a ejecutar npm run start:ia.');
 if(!status.reachable){console.log('Iniciando Ollama local…');ownedOllama=spawn(cli,['serve'],{stdio:['ignore','ignore','inherit'],env:{...process.env,OLLAMA_HOST:'127.0.0.1:11434'}});ownedOllama.on('error',e=>console.error('Ollama:',e.message));for(let i=0;i<30&&!stopping;i++){await delay(500);status=await probe556(model);if(status.reachable)break;}if(!status.reachable)throw Error('No se pudo iniciar Ollama. Abre la aplicación Ollama y vuelve a intentar.');}
 if(!status.installed){console.log(`Descargando ${model} desde Ollama (puede requerir varios GB).`);await run(cli,['pull',model],{env:{...process.env,OLLAMA_HOST:'127.0.0.1:11434'}});status=await probe556(model);if(!status.installed)throw Error('El modelo no aparece instalado.');}
 }
 if(stopping)return;
 // Refuse to accidentally test an old server on the same port.
 try{const r=await fetch(base+'/release.json',{signal:AbortSignal.timeout(1000)});await r.body?.cancel();throw Error('El puerto de Kundari ya está ocupado. Detén el servidor anterior con Control+C.');}catch(e){if(e.message.startsWith('El puerto'))throw e;}
 app=spawn(process.execPath,['server.mjs',...(process.argv.includes('--cel')?['--cel']:[]),...(process.argv.includes('--sync')?['--sync']:[])],{stdio:'inherit',env:{...process.env,HOST:'127.0.0.1',KAIRUMI_MODEL:model}});
 app.once('error',e=>{console.error(e.message);stop();process.exitCode=1;});app.once('exit',code=>{stop();if(code)process.exitCode=code;});
 let ready=false;for(let i=0;i<40&&!stopping;i++){await delay(250);try{const r=await fetch(base+'/api/kairumi/status',{signal:AbortSignal.timeout(1000)});const d=await r.json();if(r.ok&&d.configured&&d.model===model){ready=true;break;}}catch{}}
 if(stopping)return;if(!ready)throw Error('No se pudo comprobar el servidor de Kundari.');
 console.log('Probando una respuesta real de Kairumi (sin datos personales)…');
 const result=await testChat556((path,opts)=>fetch(base+path,{...opts,headers:{...opts.headers,Origin:base}}));
 if(result.ok){console.log(`Kairumi respondió con ${result.model||model} (${result.seconds}s): ${result.text.replace(/[\r\n]+/g,' ')}`);console.log(`Abre Kundari: ${base}/`);}else{console.warn(`Kairumi todavía no supera la prueba: ${result.detail}\nKundari sigue abierto para consultar el diagnóstico; no se afirma que la IA funcione.`);}
}
try{await main();}catch(e){console.error('Activación:',e.message);stop();process.exitCode=1;}
