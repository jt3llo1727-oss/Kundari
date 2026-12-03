import {financeConfig950} from './finance950.mjs';
import {createFx910} from './fx910.mjs';
// Render single instance, protected preview. Optional cloud AI pilot, no real user billing.
import {createServer} from 'node:http';
import {createHash,timingSafeEqual} from 'node:crypto';
import {resolve} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {cloudAIConfig650,createCloudAI650,cloudPath650} from './cloud-ai650.mjs';
import {createAccountApi} from './account-server.mjs';
import {static520} from './static520.mjs';
import {syncPath559} from './sync559.mjs';
import {cloudConfig575,createCloudStore575,cloudLimit575,cloudRequestLimit600} from './supabase575.mjs';
const same=(a,b)=>timingSafeEqual(createHash('sha256').update(a).digest(),createHash('sha256').update(b).digest());
export function renderConfig575(env=process.env){const hostname=env.RENDER_EXTERNAL_HOSTNAME||'',password=env.KUNDARI_PILOT_PASSWORD||'',mode=env.KUNDARI_CLOUD_MODE||'preview',port=Number(env.PORT||10000);if(!/^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.onrender\.com$/.test(hostname))throw Error('Se requiere el hostname oficial de Render.');if(password.length<24||password.length>128||/[\r\n]/.test(password)||new Set(password).size<10)throw Error('Configura una contraseña privada aleatoria de al menos 24 caracteres.');if(!['preview','account-pilot'].includes(mode)||!Number.isInteger(port)||port<1024||port>65535)throw Error('Configuración de piloto no válida.');return {hostname,origin:'https://'+hostname,password,mode,port,...(mode==='account-pilot'?{...cloudConfig575(env),snapshotLimit:cloudRequestLimit600(env),cloudAI:cloudAIConfig650(env),community910:env.KUNDARI_COMMUNITY_PILOT==='1',finance950:env.KUNDARI_FINANCE_PILOT==='1'?financeConfig950(env):{mode:'disabled'},founderEmail950:env.KUNDARI_FOUNDER_EMAIL||'',founderSecret950:env.KUNDARI_FOUNDER_SECRET||'',socialEnv:Object.fromEntries(['KUNDARI_GOOGLE_CLIENT_ID','KUNDARI_GOOGLE_CLIENT_SECRET','KUNDARI_APPLE_CLIENT_ID','KUNDARI_APPLE_CLIENT_SECRET'].map(k=>[k,env[k]])),recoveryKey996:env.KUNDARI_RECOVERY_RESEND_KEY||'',recoveryFrom996:env.KUNDARI_RECOVERY_FROM||''}:{})};}
export function createRender575(config,{root=fileURLToPath(new URL('./public',import.meta.url)),fetcher=fetch,socialFetcher=fetch,mailFetcher=fetch}={}){
 if(['manual','mp-review'].includes(config.finance950?.mode)&&(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(config.founderEmail950||'')||(config.founderSecret950||'').length<32||(config.founderSecret950||'').length>512))throw Error('Configura una fundadora y clave privada antes del modo manual.');
 if(config.finance950?.mode==='mp-review'&&(!config.cloudAI||config.finance950.accessPilot!==true))throw Error('Mercado Pago requiere el piloto de acceso Kairumi configurado y validado antes de cobrar.');
 const fx910=createFx910();
 const snapshotLimit=config.snapshotLimit??cloudLimit575;
 const directory='/tmp/kundari-pilot575',store=config.mode==='account-pilot'?createCloudStore575({url:config.url,secret:config.secret,root:directory,fetcher,requestLimit:snapshotLimit}):null;
 const cloudAI=store&&config.cloudAI?createCloudAI650({config:config.cloudAI,store,directory,fetcher}):null;
 const recovery996=config.recoveryKey996&&config.recoveryFrom996?async({email,username,code})=>{const r=await mailFetcher('https://api.resend.com/emails',{method:'POST',redirect:'error',signal:AbortSignal.timeout(10000),headers:{Authorization:'Bearer '+config.recoveryKey996,'Content-Type':'application/json'},body:JSON.stringify({from:config.recoveryFrom996,to:[email],subject:'Recupera tu acceso a Kundari',text:'Usuario: '+username+'\nCódigo de recuperación (20 minutos, un solo uso): '+code+'\nAbre '+config.origin+' y selecciona Recuperar acceso. Si no solicitaste esto, ignora el mensaje.'})});if(!r.ok)throw Error('No se pudo enviar el correo.');}:null;
 const account=store?createAccountApi({directory,host:'127.0.0.1',port:config.port,publicOrigin:config.origin,adminToken:'',founderEmail:config.founderEmail950||'',founderSecret:config.founderSecret950||'',finance950:config.finance950||{mode:'disabled'},stripeTestKey:'',persistSessions:true,store,bodyLimit:snapshotLimit,pilotAccountLimit:10,cloudAI,recovery996,socialEnv:config.socialEnv||{},socialFetcher}):null;
 return createServer({requestTimeout:60000,headersTimeout:15000,maxHeaderSize:16384},async(req,res)=>{
 const json=(status,data,headers={})=>{res.writeHead(status,{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store','X-Content-Type-Options':'nosniff',...headers});res.end(JSON.stringify(data));};
 try{
  // Render terminates TLS and redirects HTTP. Public health is deliberately non-sensitive.
  if(req.method==='GET'&&req.url==='/healthz')return json(200,{status:'process-ready',release:'0.99.6'});
  if(req.headers.host!==config.hostname||req.headers['x-forwarded-proto']!=='https'||typeof req.url!=='string'||!req.url.startsWith('/')||req.url.startsWith('//'))return json(403,{error:'Acceso HTTPS requerido.'});
  const path=new URL(req.url,config.origin).pathname;const socialCallback=config.mode==='account-pilot'&&/^\/api\/account\/social\/(google\/callback|apple\/callback)$/.test(path)&&req.method===(path.includes('/apple/')?'POST':'GET');
  const auth=typeof req.headers.authorization==='string'&&req.headers.authorization.startsWith('Basic ')?req.headers.authorization.slice(6):'';const credential=auth.length<=512?Buffer.from(auth,'base64').toString('utf8'):'';
  if(!socialCallback&&!same(credential,'kundari:'+config.password))return json(401,{error:'Beta privada. Se requiere autorización.'},{'WWW-Authenticate':'Basic realm="Kundari beta privada", charset="UTF-8"'});
  res.setHeader('Content-Security-Policy',"frame-ancestors 'none'; base-uri 'self'");res.setHeader('Strict-Transport-Security','max-age=86400');res.setHeader('X-Robots-Tag','noindex, nofollow');res.setHeader('Referrer-Policy','no-referrer');res.setHeader('X-Frame-Options','DENY');res.setHeader('X-Content-Type-Options','nosniff');
  if(!socialCallback&&(req.headers['sec-fetch-site']==='cross-site'||req.headers.origin&&req.headers.origin!==config.origin))return json(403,{error:'Origen no autorizado.'});
  if(await fx910(req,res,path))return;
  if(path==='/api/pilot575/status'&&req.method==='GET'){if(!store)return json(200,{mode:'preview',storage:'browser-only',payments:'disabled',ai:'disabled'});await store.readdir(directory);return json(200,{mode:'account-pilot',storage:'supabase-reachable',payments:config.finance950?.mode||'disabled',ai:cloudAI?'cloud-pilot-configured':'disabled',snapshotLimit});}
  if(path==='/api'||path.startsWith('/api/')){if(account&&(syncPath559(path,req.method)||/^\/api\/account\/recovery\/(request|reset)$/.test(path)&&req.method==='POST'||socialCallback||(path==='/api/account/social/unlink'||/^\/api\/account\/social\/(google|apple)\/start$/.test(path))&&req.method==='POST'||config.founderEmail950&&config.founderSecret950&&path==='/api/account/founder/overview'&&req.method==='POST'||config.finance950?.mode&&config.finance950.mode!=='disabled'&&/^\/api\/account\/finance950\/(orders|order|trial|cancel|admin|review|expense)$/.test(path)||config.community910&&/^\/api\/account\/pilot900\/(community|profile|follow|publish|unpublish|feed|notices|read-notices)$/.test(path)||cloudAI&&cloudPath650(path,req.method)||path==='/api/account/username-availability'&&req.method==='POST')&&await account(req,res,path))return;return json(403,{error:'Servicio deshabilitado en beta privada.'});}
  await static520(req,res,root);
 }catch{if(!res.headersSent)json(503,{error:'Servicio no disponible.'});else res.destroy();}
 });
}
if(process.argv[1]&&import.meta.url===pathToFileURL(resolve(process.argv[1])).href){try{const config=renderConfig575();const s=createRender575(config);s.listen(config.port,'0.0.0.0',()=>console.log('Kundari 0.99.6 · piloto privado · '+config.mode));process.once('SIGTERM',()=>s.close(()=>process.exit(0)));}catch(e){console.error('No se inició el piloto:',e.message);process.exitCode=1;}}
