import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {tier9951,actionFeature9951,features9951,permits9951} from '../public/entitlements9951.js';
import {chrome534} from '../public/appearance530.js';
import {contrast} from '../public/personalization.js';
const read=f=>readFileSync(new URL('../'+f,import.meta.url),'utf8');
test('membership defaults to Free, only verified current account and valid access grant Premium',()=>{
 const now=10000, paid={access:{active:true,plan:'month',end:now+100}};
 assert.equal(tier9951(paid,false,false,now),'free');
 assert.equal(tier9951(paid,true,false,now),'premium');
 assert.equal(tier9951({...paid,access:{...paid.access,end:now}},true,false,now),'free');
 assert.equal(tier9951({access:{active:true,plan:'pro',end:now+100}},true,false,now),'free');
 assert.equal(tier9951({},false,true,now),'free');
 assert.equal(tier9951({},true,true,now),'pro');
 assert.equal(tier9951({billing:{history:[paid]}},true,false,now),'free');
});
test('catalog identifies only explicit premium actions; recovery and existing reading remain accessible',()=>{
 for(const action of ['font-import','export-docx','k312-batch']){const f=actionFeature9951(action);assert.equal(f.tier,'premium');assert.equal(permits9951('free',f),false);assert.equal(permits9951('premium',f),true);assert.ok(f.alternative);}
 for(const action of ['open-note','backup','restore','print-note','font-apply','share-text9930'])assert.equal(permits9951('free',actionFeature9951(action)),true);
 for(const f of features9951.filter(f=>f.state==='planned'))assert.equal(permits9951('pro',f),false);
});
test('theme header and inverse action colors have accessible contrast in all chosen hue families',()=>{
 for(const c of ['#b82c3a','#32834f','#3a6acc','#7653a2','#caa34f','#ffffff','#000000','#ffff99']){
 const x=chrome534(c);assert.equal(x.bg,c);assert.equal(x.buttonBg,x.ink);assert.equal(x.buttonInk,c);assert.ok(contrast(x.bg,x.ink)>=4.5);}
});
test('pet settings own navigation category and preserve room, wardrobe and widget mounting; tier shine uses selected color and reduced motion',()=>{
 const app=read('public/app.js'),css=read('public/styles.css');
 assert.match(app,/\['pet','Mi mascota','Compañero/);assert.match(app,/id="k287-pet">\$\{pet\(\)\}/);assert.doesNotMatch(app,/class="k9950-pet-entry"/);
 assert.match(app,/mountPetSettings9951\(id==='k287-pet'\)/);assert.match(app,/\['wardrobe','Accesorios'/);
 assert.match(css,/k9951-sweep 4\.5s/);assert.match(css,/--tier-base:var\(--k534-chrome-bg/);assert.match(css,/prefers-reduced-motion:reduce\).*k9938-premium-tier/);
 assert.match(read('public/sw.js'),/'entitlements9951.js'/);
});
