import test from 'node:test';
import assert from 'node:assert/strict';
import {prefs9952,chromeTokens9952,applyVisual9952,snapshot9952,applySnapshot9952,previewPaper9952} from '../public/appearance9952.js';
import {palette530} from '../public/appearance530.js';
import {contrast} from '../public/personalization.js';
import {readFileSync} from 'node:fs';
const p=palette530('#9b7a31','light');
test('synchronized navigation uses identical exact bases including golden and custom themes',()=>{
 for(const color of ['#9b7a31','#244d77','#3d6555','#e0d0ff','#ffffff','#000000'])for(const mode of ['light','dark']){
 const palette=palette530(color,mode),t=chromeTokens9952({},palette);
 assert.equal(t.topBg,color);assert.equal(t.sideBg,color);assert.equal(t.topInk,t.sideInk);assert.ok(contrast(t.topInk,color)>=4.5);
 assert.equal(t.button,mode==='dark'?'#25262b':'#ffffff');assert.ok(contrast(t.buttonInk,t.button)>=4.5);
 }
});
test('independent settings survive sync toggle; no accidental opacity when removing wallpaper',()=>{
 const profile={appearance9952:{sync:false,top:{color:'#123456',opacity:80},side:{color:'#654321',opacity:100}}};
 const t=chromeTokens9952(profile,p);assert.equal(t.t,'#123456');assert.equal(t.base,'#654321');
 profile.appearance9952.sync=true;assert.equal(chromeTokens9952(profile,p).t,'#654321');
 assert.equal(profile.appearance9952.top.color,'#123456');assert.equal(chromeTokens9952(profile,p,true).topBg,'transparent');
 profile.appearance9952.sync=false;assert.equal(chromeTokens9952(profile,p).topBg,t.topBg);
});
test('preferences clamp malformed inputs and mobile dock is four unique valid destinations',()=>{
 const a=prefs9952({top:{height:500,opacity:-1,color:'url(evil)'},side:{width:0},dock:{ids:['agenda','agenda','invalid','audio']},surface:{opacity:0},motion:false});
 assert.equal(a.top.height,76);assert.equal(a.top.opacity,0);assert.equal(a.top.color,'auto');assert.equal(a.side.width,200);assert.equal(a.dock.ids.length,4);assert.equal(new Set(a.dock.ids).size,4);assert.equal(a.surface.opacity,0);assert.equal(a.motion,false);
});
test('appearance snapshots are independent, only contain appearance, and restore without touching notes or credentials',()=>{
 const profile={theme:'sage',name:'Ana',pet:'Hurón',appearance9952:{top:{style:'glass'}},private:'private'},s=snapshot9952(profile);
 assert.equal(s.name,undefined);assert.equal(s.pet,undefined);assert.equal(s.private,undefined);
 s.appearance9952.top.style='uniform';assert.equal(profile.appearance9952.top.style,'glass');applySnapshot9952(profile,s);
 assert.equal(profile.name,'Ana');assert.equal(profile.pet,'Hurón');assert.equal(profile.appearance9952.top.style,'uniform');
});
test('document outside and inside remain separate and original note remains unchanged',()=>{
 const note={title:'A',html:'<p>texto</p>',backdrop315:{kind:'solid',color:'#eacaca',opacity:75},guide:{paperColor:'#fafafa'},appearance:{paper:'grid'}};
 const original=structuredClone(note),v=previewPaper9952(note,true);assert.equal(v.css.image,'linear-gradient(#eacaca,#eacaca)');assert.equal(v.paper,'#fafafa');assert.equal(v.css.opacity,.75);assert.equal(v.type,'grid');assert.deepEqual(note,original);
 assert.equal(previewPaper9952({},true).paper,'#292b30');assert.notEqual(previewPaper9952({},false).paper,'#292b30');
});
test('CSS tokens never change whole element opacity, retain user profile attributes and reset ambient',()=>{
 const values=new Map(),root={dataset:{},style:{setProperty:(k,v)=>values.set(k,v)}};
 const profile={appearance9952:{top:{style:'glass'},surface:{opacity:0},motion:false}};
 applyVisual9952(root,profile,p,true);assert.equal(values.get('--k52-top-bg'),'transparent');assert.equal(values.get('--k52-global-bg'),'transparent');assert.equal(root.dataset.k9952Motion,'false');
 applyVisual9952(root,profile,p,false);assert.notEqual(values.get('--k52-top-bg'),'transparent');assert.equal(root.dataset.k9952Ambient,'false');
});
test('release caches both new modules; cloud pilot cannot grant free AI',()=>{
 const sw=readFileSync(new URL('../public/sw.js',import.meta.url),'utf8'),server=readFileSync(new URL('../account-server.mjs',import.meta.url),'utf8');
 assert.match(sw,/appearance9952\.js/);assert.match(sw,/appearance-studio9952\.js/);assert.match(server,/const cloudAccess9950=access\.active;/);
});
