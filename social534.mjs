// Server-only authorization-code flow. No provider secrets are delivered to the browser.
import {randomBytes,createHash,createPublicKey,verify} from 'node:crypto';
const rand=()=>randomBytes(32).toString('base64url');
const sha=x=>createHash('sha256').update(x).digest('base64url');
const fail=(status,message)=>Object.assign(Error(message),{status});
const providers={google:{authorize:'https://accounts.google.com/o/oauth2/v2/auth',token:'https://oauth2.googleapis.com/token',keys:'https://www.googleapis.com/oauth2/v3/certs',issuers:['https://accounts.google.com','accounts.google.com']},apple:{authorize:'https://appleid.apple.com/auth/authorize',token:'https://appleid.apple.com/auth/token',keys:'https://appleid.apple.com/auth/keys',issuers:['https://appleid.apple.com']}};
export function verifyIdentity534(jwt,jwks,{provider,clientId,nonce,now=Math.floor(Date.now()/1000)}){
 const parts=String(jwt||'').split('.');if(parts.length!==3||parts.some(p=>!p||p.length>24000||!/^[A-Za-z0-9_-]+$/.test(p)))throw Error('Token inválido');
 const [header,claims]=parts.slice(0,2).map(p=>JSON.parse(Buffer.from(p,'base64url').toString('utf8')));const key=jwks.keys?.find(k=>k.kid===header.kid&&k.kty==='RSA'&&(!k.alg||k.alg==='RS256')&&(!k.use||k.use==='sig'));
 if(header.alg!=='RS256'||!key||!verify('RSA-SHA256',Buffer.from(parts.slice(0,2).join('.')),createPublicKey({key,format:'jwk'}),Buffer.from(parts[2],'base64url')))throw Error('Firma inválida');
 const aud=Array.isArray(claims.aud)?claims.aud:[claims.aud];if(!providers[provider]?.issuers.includes(claims.iss)||!aud.includes(clientId)||(aud.length>1&&claims.azp!==clientId)||(claims.azp&&claims.azp!==clientId)||!Number.isFinite(claims.exp)||claims.exp<=now||!Number.isFinite(claims.iat)||claims.iat>now+60||claims.iat<now-900||claims.nonce!==nonce||typeof claims.sub!=='string'||!claims.sub||claims.sub.length>255)throw Error('Identidad inválida');
 if(![true,'true'].includes(claims.email_verified)||typeof claims.email!=='string'||claims.email.length>254||!/^\S+@\S+\.\S+$/.test(claims.email))throw Error('Correo no verificado');return {sub:claims.sub,email:claims.email.toLowerCase()};
}
export function createSocial534({publicOrigin='',env=process.env,fetcher=fetch,now=Date.now}={}){
 const configs=Object.fromEntries(Object.keys(providers).map(p=>[p,{...providers[p],clientId:env['KUNDARI_'+p.toUpperCase()+'_CLIENT_ID'],secret:env['KUNDARI_'+p.toUpperCase()+'_CLIENT_SECRET']} ]));const pending=new Map();
 const enabled=p=>!!(publicOrigin.startsWith('https://')&&configs[p]?.clientId&&configs[p]?.secret);
 const availability=secure=>Object.fromEntries(Object.keys(configs).map(p=>[p,!!secure&&enabled(p)]));
 const redirect=p=>publicOrigin+'/api/account/social/'+p+'/callback';
 const cookie=(p,value,age)=>`kundari_social_${p}=${value}; Path=/api/account/social/${p}/callback; HttpOnly; Secure; SameSite=${p==='apple'?'None':'Lax'}; Max-Age=${age}`;
 function start(p){if(!enabled(p))throw fail(503,'Este acceso todavía no está configurado.');for(const [k,v] of pending)if(v.until<=now())pending.delete(k);if(pending.size>=1000)throw fail(429,'Intenta más tarde.');const c=configs[p],state=rand(),nonce=rand(),binding=rand(),verifier=rand();pending.set(state,{p,nonce,binding,verifier,until:now()+600000});const u=new URL(c.authorize);for(const [k,v] of Object.entries({client_id:c.clientId,redirect_uri:redirect(p),response_type:'code',scope:p==='apple'?'email':'openid email',state,nonce,...(p==='apple'?{response_mode:'form_post'}:{code_challenge:sha(verifier),code_challenge_method:'S256'})}))u.searchParams.set(k,v);return {url:u.href,cookie:cookie(p,binding,600)};}
 async function callback(p,params,cookies=''){
 if(!enabled(p))throw fail(503,'Acceso no configurado.');const state=params.get('state'),entry=pending.get(state),binding=cookies.match(new RegExp('(?:^|;\\s*)kundari_social_'+p+'=([A-Za-z0-9_-]{43})(?:;|$)'))?.[1];if(!entry||entry.p!==p||entry.until<=now()||binding!==entry.binding)throw fail(403,'Solicitud de acceso inválida o vencida.');pending.delete(state);const code=params.get('code');if(params.has('error')||!code||code.length>8192)throw fail(400,'Acceso cancelado.');const c=configs[p],body=new URLSearchParams({client_id:c.clientId,client_secret:c.secret,code,grant_type:'authorization_code',redirect_uri:redirect(p),...(p==='google'?{code_verifier:entry.verifier}:{})});const r=await fetcher(c.token,{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body,redirect:'error',signal:AbortSignal.timeout(15000)});if(!r.ok)throw Error('Intercambio no disponible');const {id_token}=await r.json();const keys=await fetcher(c.keys,{redirect:'error',signal:AbortSignal.timeout(15000)});if(!keys.ok)throw Error('Claves no disponibles');const identity=verifyIdentity534(id_token,await keys.json(),{provider:p,clientId:c.clientId,nonce:entry.nonce,now:Math.floor(now()/1000)});return {...identity,provider:p};
 }
 return {start,callback,availability,clear:p=>cookie(p,'',0)};
}
