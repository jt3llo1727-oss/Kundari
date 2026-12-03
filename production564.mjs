import {createFx910} from './fx910.mjs';
// Restricted, single-instance deployment behind a TLS reverse proxy. Not the local development server.
import {createServer} from 'node:http';
import {createHash,timingSafeEqual} from 'node:crypto';
import {mkdir,realpath,stat,access} from 'node:fs/promises';
import {constants} from 'node:fs';
import {resolve,sep} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {static520} from './static520.mjs';
import {syncPath559} from './sync559.mjs';
import {createAccountApi} from './account-server.mjs';
const digest=s=>createHash('sha256').update(s).digest();
const matches=(a,b)=>typeof a==='string'&&a.length<=256&&timingSafeEqual(digest(a),digest(b));
export function config564(env=process.env){
 const domain=env.KUNDARI_DOMAIN||'',secret=env.KUNDARI_PROXY_SECRET||'',mode=env.KUNDARI_DEPLOY_MODE||'preview',directory=env.KUNDARI_DATA_DIR||'',port=Number(env.PORT||4173);
 if(!/^(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z](?:[a-z0-9-]{0,61}[a-z0-9])?$/.test(domain)||/\.(?:local|localhost|invalid|test|example)$/.test(domain))throw Error('Configura un dominio DNS válido, sin https ni ruta.');
 if(!/^[a-f0-9]{64}$/.test(secret)||/^([a-f0-9])\1{63}$/.test(secret))throw Error('Genera KUNDARI_PROXY_SECRET con openssl rand -hex 32.');
 if(!['preview','account-pilot'].includes(mode))throw Error('Solo se permite preview o account-pilot.');
 if(!directory||!directory.startsWith('/')||!Number.isInteger(port)||port<1024||port>65535)throw Error('Directorio persistente absoluto y puerto válidos requeridos.');
 return {domain,origin:`https://${domain}`,secret,mode,directory:resolve(directory),port};
}
export async function createProduction564(config,root=fileURLToPath(new URL('./public',import.meta.url))){
 const base=await realpath(root);await mkdir(config.directory,{recursive:true,mode:0o700});const directory=await realpath(config.directory);
 if(directory===base||directory.startsWith(base+sep)||base.startsWith(directory+sep))throw Error('Los datos deben estar separados de los archivos públicos.');
 await access(directory,constants.R_OK|constants.W_OK);if(!(await stat(directory)).isDirectory())throw Error('Directorio de datos inválido.');
 // No founder credentials, admin token, social callbacks or AI APIs exposed by this server.
 const account=config.mode==='account-pilot'?createAccountApi({directory,host:'127.0.0.1',port:config.port,publicOrigin:config.origin,adminToken:'',founderEmail:'',founderSecret:''}):null;
 const fx910=createFx910();
 return createServer({requestTimeout:120000,headersTimeout:15000,maxHeaderSize:16384},async(req,res)=>{
 const reply=(status,data)=>{res.writeHead(status,{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store','X-Content-Type-Options':'nosniff'});res.end(JSON.stringify(data));};
 try{
  // Proxy overwrites this secret and forwarding metadata. A direct request must fail closed.
  if(req.headers.host!==config.domain||req.headers['x-forwarded-proto']!=='https'||!matches(req.headers['x-kundari-proxy'],config.secret))return reply(403,{error:'Acceso directo no autorizado.'});
  res.setHeader('Strict-Transport-Security','max-age=86400');res.setHeader('X-Robots-Tag','noindex, nofollow');res.setHeader('Referrer-Policy','no-referrer');res.setHeader('X-Frame-Options','DENY');res.setHeader('X-Content-Type-Options','nosniff');
  if(!req.url.startsWith('/')||req.url.startsWith('//'))return reply(400,{error:'Solicitud inválida.'});
  const path=new URL(req.url,config.origin).pathname;
  if(path==='/healthz'&&req.method==='GET'){try{await access(directory,constants.R_OK|constants.W_OK);return reply(200,{status:'ready',mode:config.mode,release:'0.99.20',payments:'disabled'});}catch{return reply(503,{status:'unavailable'});}}
  if(path==='/api'||path.startsWith('/api/')){
   if(req.headers.origin&&req.headers.origin!==config.origin||req.headers['sec-fetch-site']==='cross-site')return reply(403,{error:'Origen no autorizado.'});
   if(await fx910(req,res,path))return;
   if(account&&syncPath559(path,req.method)&&await account(req,res,path))return;
   return reply(403,{error:'Servicio no habilitado en este piloto privado.'});
  }
  await static520(req,res,base);
 }catch{if(!res.headersSent)reply(500,{error:'No se pudo completar la solicitud.'});else res.destroy();}
 });
}
if(process.argv[1]&&import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
 const config=config564();const server=await createProduction564(config);server.on('error',e=>{console.error('Error de inicio:',e.code||'servidor');process.exitCode=1;});server.listen(config.port,'0.0.0.0',()=>console.log(`Kundari 0.99.20 · ${config.mode} · detrás del proxy HTTPS para ${config.domain}`));
 for(const signal of ['SIGTERM','SIGINT'])process.once(signal,()=>{server.close(()=>process.exit(0));setTimeout(()=>process.exit(1),10000).unref();});
}
