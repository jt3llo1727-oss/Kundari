import test from 'node:test';
import assert from 'node:assert/strict';
import {localReply9911} from '../public/kairumi-local9911.js';
import {membershipGuide9911,renewalNotices9911,proPrices9911,aiExtras9911} from '../public/membership9911.js';
import {cloudRequest650} from '../public/cloud-ai650.js';
import {readFileSync} from 'node:fs';
test('9911: only exact simple local intents, never intercept substantive question',()=>{
 assert.match(localReply9911('¡Holaaa!',{profile:{preferredName999:'Estudiante'}}),/Estudiante/);
 assert.ok(localReply9911('Gracias'));assert.equal(localReply9911('Hola, explícame el corazón'),null);assert.equal(localReply9911('¿Qué son los pendientes?'),null);
});
test('9911: renewal reminders use confirmed server access, 48 and 24 h, daily exception',()=>{
 const now=1_800_000_000_000, a={active:true,plan:'month',end:now+47*3600000};
 assert.equal(renewalNotices9911(a,now).length,1);assert.equal(renewalNotices9911(a,now+24*3600000).length,2);assert.equal(renewalNotices9911(a,a.end).length,0);assert.equal(renewalNotices9911({...a,role:'founder'},now).length,0);assert.equal(renewalNotices9911({...a,plan:'day',end:now+3*3600000},now).length,1);assert.equal(renewalNotices9911({...a,active:false},now).length,0);
});
test('9911: pricing proposal explicitly not purchasable, preserves separate names and periods',()=>{
 assert.deepEqual(proPrices9911,{day:49,week:139,fortnight:199,month:299,quarter:799,semester:1499,year:2499});assert.deepEqual(aiExtras9911,{essential:0,plus:59,max:199});const html=membershipGuide9911();assert.match(html,/todavía no contratables/);assert.match(html,/\+\$59 MXN\/mes/);assert.match(html,/\+\$199 MXN\/mes/);assert.match(html,/1,199/);assert.doesNotMatch(html,/<button|checkoutUrl/);
});
test('9911: session consent is revocable and account scoped; no automatic cloud memory',async()=>{
 let allowed=false,scope='account:test%40example.test',calls=[];
 const api=cloudRequest650(async(path,opts)=>{calls.push(path);assert.equal(JSON.parse(opts.body).cloudConsent650,true);return Response.json({ok:true});},{hostname:'kundari.onrender.com',scope:()=>scope,consent:()=>allowed});
 const send=()=>api('/api/kairumi/chat',{method:'POST',body:'{}'});
 assert.equal((await send()).status,403);assert.equal(calls.length,0);allowed=true;assert.equal((await send()).status,200);assert.equal((await send()).status,200);allowed=false;assert.equal((await send()).status,403);assert.equal(calls.length,2);assert.deepEqual(await (await api('/api/kairumi/memory',{method:'POST',body:'{}'})).json(),{items:[]});scope='local';assert.equal((await send()).status,401);
});
test('9911: free pilot remains opt-in and does not bypass quota',async()=>{
 const {cloudAIConfig650}=await import('../cloud-ai650.mjs');const env={KAIRUMI_CLOUD_AI:'openai-pilot',KUNDARI_CLOUD_MODE:'account-pilot',OPENAI_API_KEY:'sk-fictitious-key-for-unit-tests-only',KAIRUMI_CLOUD_MODEL:'test'};
 assert.equal(cloudAIConfig650(env).freePilot,false);assert.equal(cloudAIConfig650({...env,KAIRUMI_FREE_PILOT:'1'}).freePilot,true);
 const src=readFileSync(new URL('../cloud-ai650.mjs',import.meta.url),'utf8');assert.match(src,/q.total>=20/);assert.match(src,/q.accounts\[id\]\|\|0\)>=5/);
});
test('9911: profile metrics and wallet separate, founder mask monochrome, cache includes new modules',()=>{
 const read=f=>readFileSync(new URL('../public/'+f,import.meta.url),'utf8'), app=read('app.js'),css=read('styles.css'),sw=read('sw.js');assert.match(app,/k9911-profile-overview/);assert.match(app,/k9911-wallet-summary/);assert.match(css,/k997-founder-avatar .k544-official-logo\{background:#111!important\}/);assert.match(css,/data-appearance=dark\] #k287-profile .k997-founder-avatar .k544-official-logo\{background:#fff!important\}/);assert.match(sw,/membership9911.js/);assert.match(sw,/kairumi-local9911.js/);
});
