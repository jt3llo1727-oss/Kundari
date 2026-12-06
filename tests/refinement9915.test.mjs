import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createServer} from 'node:http';
import {fileURLToPath} from 'node:url';
import {static520} from '../static520.mjs';
import {assistantName9913,newerRelease9915} from '../public/refinement9913.js';
const root=fileURLToPath(new URL('../public',import.meta.url));
const read=p=>readFileSync(new URL('../public/'+p,import.meta.url),'utf8');
test('9915 checks versions numerically without accepting invalid versions or downgrades',()=>{assert.equal(newerRelease9915('0.99.12','0.99.15'),true);assert.equal(newerRelease9915('0.99.15','0.99.15'),false);assert.equal(newerRelease9915('0.99.15','1.0.0'),true);assert.equal(newerRelease9915('0.99.15','0.99.9'),false);assert.equal(newerRelease9915('0.99.15','bad'),false);});
test('9915 versioned entry and imports use real HTTP static routes, fallback navigation works without clearing site data',async t=>{const server=createServer((req,res)=>static520(req,res,root));await new Promise(r=>server.listen(0,'127.0.0.1',r));t.after(()=>{server.closeAllConnections();return new Promise(r=>server.close(r));});const base='http://127.0.0.1:'+server.address().port;
 const html=await fetch(base+'/actualizar');assert.equal(html.status,200);assert.equal(html.headers.get('cache-control'),'no-store');const body=await html.text();assert.match(body,/data-kundari-release="0.99.39"/);assert.match(body,/src="\/_kundari\/0.99.39-r1\/app.js"/);assert.match(body,/href="\/_kundari\/0.99.39-r1\/styles.css"/);
 for(const path of ['app.js','refinement9913.js','styles.css']){const res=await fetch(base+'/_kundari/0.99.39-r1/'+path);assert.equal(res.status,200);assert.equal(res.headers.get('cache-control'),'private, max-age=31536000, immutable');assert.equal(await res.text(),read(path));}
 for(const path of ['/_kundari/0.99.18/app.js','/_kundari/0.99.39-r1/index.html','/_kundari/0.99.39-r1/api/account/status'])assert.equal((await fetch(base+path)).status,404);
 assert.equal((await fetch(base+'/release.json')).headers.get('cache-control'),'no-store');assert.equal((await fetch(base+'/sw.js')).headers.get('cache-control'),'no-store');});
test('9915 pet name remains the single companion identity; preferred user name is independent',()=>{const profile={pet:'Hurón',petName:'Dante',preferredName999:'Luz',history:['a']},before=structuredClone(profile);assert.equal(assistantName9913(profile),'Dante');assert.deepEqual(profile,before);assert.equal(assistantName9913({pet:'Sin mascota'}),'Kiremi');const app=read('app.js');const personal=app.slice(app.indexOf('function personalName999'),app.indexOf('function mountWelcome999'));assert.doesNotMatch(personal,/name="assistant"|profile\.petName\s*=/);assert.match(personal,/preferredName999/);const welcome=app.slice(app.indexOf('function mountWelcome999'),app.indexOf('// Optional cognitive preferences'));assert.match(welcome,/Soy \$\{assistantName\(\)\}/);assert.doesNotMatch(welcome,/Personalizar conversación|Cómo quieres que te llame/);assert.match(read('kairumi-personal.js'),/assistantName9913\(ctx.state.profile\)/);});
