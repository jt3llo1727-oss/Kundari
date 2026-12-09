import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {planPrice9956,periods9956,quote9956,inlinePages9956} from '../public/membership9956.js';
test('all seven periods preserve approved prices; Free is always zero',()=>{
 assert.deepEqual(periods9956.map(p=>planPrice9956('premium',p.id)),[29,69,99,149,399,699,1199]);
 assert.deepEqual(periods9956.map(p=>planPrice9956('pro',p.id)),[49,139,199,299,799,1499,2499]);
 assert.ok(periods9956.every(p=>planPrice9956('free',p.id)===0));
});
test('custom quote is bounded, exact packages retain original reference prices',()=>{
 assert.deepEqual(quote9956(1000),{units:1000,cents:19900,estimate:false});
 assert.deepEqual(quote9956(137),{units:137,cents:3973,estimate:true});
 for(const n of [0,-2,1.5,Infinity,100001])assert.equal(quote9956(n),null);
});
test('in-page navigation retains home and removes nested pages on back',()=>{
 const panels=[];const password={value:'secret'};const make=()=>({hidden:false,querySelectorAll(){return [password]},querySelector(sel){return sel==='.k56-back'?{onclick:null}:sel==='.k56-detail'?{body:true}:{focus(){}};},scrollIntoView(){},remove(){panels.splice(panels.indexOf(this),1);}});
 const home=make(),panel={ownerDocument:{activeElement:{focus(){}},defaultView:{scrollY:0,scrollTo(){}},createElement:make},append(x){panels.push(x);}};
 const nav=inlinePages9956(panel,home);nav.open('Uno');assert.equal(home.hidden,true);assert.equal(password.value,'');nav.open('Dos');assert.equal(panels[0].hidden,true);nav.back();assert.equal(panels.length,1);assert.equal(panels[0].hidden,false);nav.home();assert.equal(home.hidden,false);assert.equal(panels.length,0);
});
test('membership module is versioned and uses server checkout instead of simulations',()=>{
 const app=readFileSync('public/app.js','utf8'),source=readFileSync('public/membership9956.js','utf8'),sw=readFileSync('public/sw.js','utf8');
 assert.match(app,/mountMembership9956\(root.querySelector\('#k287-billing'\)/);
 assert.match(sw,/membership9956\.js/);
 assert.match(source,/checkout995\(request/);
 assert.doesNotMatch(source,/startDemo\(|openDialog\(/);
 assert.match(source,/invite-redeem/);
});
