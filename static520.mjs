import {createReadStream,readFileSync} from 'node:fs';
import {stat,realpath,readFile} from 'node:fs/promises';
import {gzip} from 'node:zlib';
import {promisify} from 'node:util';
import {pipeline} from 'node:stream';
import {resolve,sep,extname} from 'node:path';
const types={'.wasm':'application/wasm','.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'text/javascript; charset=utf-8','.mjs':'text/javascript; charset=utf-8','.json':'application/json','.webmanifest':'application/manifest+json','.svg':'image/svg+xml','.png':'image/png','.webp':'image/webp','.jpg':'image/jpeg','.jpeg':'image/jpeg','.pdf':'application/pdf','.wav':'audio/wav','.mp3':'audio/mpeg','.m4a':'audio/mp4','.ogg':'audio/ogg','.woff':'font/woff','.woff2':'font/woff2','.ttf':'font/ttf','.otf':'font/otf','.txt':'text/plain; charset=utf-8','.epub':'application/epub+zip','.docx':'application/vnd.openxmlformats-officedocument.wordprocessingml.document','.pptx':'application/vnd.openxmlformats-officedocument.presentationml.presentation','.xlsx':'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'};
export function byteRange520(header,size){if(!header)return null;const m=/^bytes=(\d*)-(\d*)$/.exec(header);if(!m||(!m[1]&&!m[2])||size<=0)return false;let start=m[1]?Number(m[1]):Math.max(0,size-Number(m[2])),end=m[1]&&m[2]?Math.min(size-1,Number(m[2])):size-1;if(!Number.isSafeInteger(start)||!Number.isSafeInteger(end)||start<0||start>=size||end<start||(!m[1]&&Number(m[2])===0))return false;return {start,end};}
// Compress only public, textual static resources. Keep the original files and range semantics.
const zip590=promisify(gzip), maxFile590=2*1024*1024, maxCache590=8*1024*1024;
const compressed590=new Map(), pending590=new Map();let cacheBytes590=0;
const compressible590=new Set(['.html','.css','.js','.mjs','.json','.webmanifest','.svg','.txt']);
export function gzipAccepted590(value){
 const values=new Map();
 for(const entry of String(value||'').toLowerCase().split(',')){
  const [name,...params]=entry.trim().split(';');if(!name)continue;
  const q=params.find(p=>/^\s*q\s*=/.test(p));const weight=q?Number(q.split('=')[1]):1;
  values.set(name.trim(),Number.isFinite(weight)&&weight>=0&&weight<=1?weight:0);
 }
 return (values.get('gzip')??values.get('*')??0)>0;
}
async function compressedAsset590(file,info){
 const key=JSON.stringify([file,info.size,info.mtimeMs,info.ctimeMs]);
 if(compressed590.has(key)){const hit=compressed590.get(key);compressed590.delete(key);compressed590.set(key,hit);return hit;}
 if(pending590.has(key))return pending590.get(key);
 if(pending590.size>=4)return null;
 const task=(async()=>{
  const original=await readFile(file);if(original.length!==info.size||original.length>maxFile590)return null;
  const result=await zip590(original,{level:6});if(result.length>=original.length)return null;
  const latest=await stat(file);if(latest.mtimeMs!==info.mtimeMs||latest.ctimeMs!==info.ctimeMs||latest.size!==info.size)return null;
  while(compressed590.size&&(cacheBytes590+result.length>maxCache590||compressed590.size>=256)){
   const oldest=compressed590.keys().next().value;cacheBytes590-=compressed590.get(oldest).length;compressed590.delete(oldest);
  }
  compressed590.set(key,result);cacheBytes590+=result.length;return result;
 })().catch(()=>null).finally(()=>pending590.delete(key));
 pending590.set(key,task);return task;
}
const metadata520=JSON.parse(readFileSync(new URL('./public/release.json',import.meta.url),'utf8')), release520=metadata520.version, build520=metadata520.build||release520;
export async function static520(req,res,root){
 if(!['GET','HEAD'].includes(req.method)){res.writeHead(405,{Allow:'GET, HEAD'});return res.end();}
 try{
  let p=decodeURIComponent(new URL(req.url,'http://localhost').pathname);
  const versioned=p.startsWith('/_kundari/');
  if(versioned){const match=/^\/_kundari\/(\d+\.\d+\.\d+(?:-r\d+)?)\/((?:[\w.-]+\/)*[\w.-]+)$/.exec(p);if(!match||match[1]!==build520||match[2].split('/').some(x=>x==='.'||x==='..')||!(/^(?:assets|vendor)\//.test(match[2])||/^[\w.-]+\.(?:js|mjs|css)$/.test(match[2]))){res.writeHead(404,{'Cache-Control':'no-store'});return res.end();}p='/'+match[2];}
  if(p==='/actualizar')p='/index.html';
  const f=resolve(root,'.'+(p==='/'?'/index.html':p)),base=await realpath(root);
  if(!f.startsWith(root+sep)){res.writeHead(403);return res.end();}
  const file=await realpath(f);if(!file.startsWith(base+sep)){res.writeHead(403);return res.end();}
  const info=await stat(file);if(!info.isFile()){res.writeHead(404);return res.end();}
  const extension=extname(file).toLowerCase();
  const headers={'Content-Type':types[extension]||'application/octet-stream','X-Content-Type-Options':'nosniff','Referrer-Policy':'no-referrer','X-Frame-Options':res.getHeader?.('X-Frame-Options')||'SAMEORIGIN','Permissions-Policy':'geolocation=(), payment=(), usb=()','Content-Security-Policy':res.getHeader?.('Content-Security-Policy')||"base-uri 'self'; frame-ancestors 'self'",'Cache-Control':'no-cache','Accept-Ranges':'bytes'};
  const eligible=compressible590.has(extension)&&info.size>=1024&&info.size<=maxFile590;
  if(eligible)headers.Vary='Accept-Encoding';
  const fresh=['/','/index.html','/sw.js','/release.json'].includes(p);
  if(fresh)headers['Cache-Control']='no-store';
  if(versioned)headers['Cache-Control']='private, max-age=31536000, immutable';
  const range=byteRange520(req.headers.range,info.size);
  if(range===false){res.writeHead(416,{...headers,'Content-Range':`bytes */${info.size}`,'Content-Length':0});return res.end();}
  // Keep range requests in identity encoding, even if the client also accepts gzip.
  const packed=eligible&&!range&&gzipAccepted590(req.headers['accept-encoding'])?await compressedAsset590(file,info):null;
  if(res.destroyed)return;
  if(packed){headers['Content-Encoding']='gzip';headers['Accept-Ranges']='none';}
  if(!fresh){
   const etag=`W/"${info.size.toString(16)}-${Math.trunc(info.mtimeMs).toString(16)}-${Math.trunc(info.ctimeMs).toString(16)}-0590-${packed?'gzip':'identity'}"`;
   headers.ETag=etag;
   if(!req.headers.range&&String(req.headers['if-none-match']||'').split(',').map(x=>x.trim()).some(x=>x===etag||x==='*')){res.writeHead(304,headers);return res.end();}
  }
  if(range){headers['Content-Range']=`bytes ${range.start}-${range.end}/${info.size}`;headers['Content-Length']=range.end-range.start+1;}
  else headers['Content-Length']=packed?packed.length:info.size;
  res.writeHead(range?206:200,headers);
  if(req.method==='HEAD'||!info.size)return res.end();
  if(packed)return res.end(packed);
  const stream=createReadStream(file,range||{});pipeline(stream,res,()=>{});
 }catch{if(!res.headersSent){res.writeHead(404);res.end('No encontrado');}else res.destroy();}
}
