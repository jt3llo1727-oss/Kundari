import test from 'node:test';
import assert from 'node:assert/strict';
import {mountStudio9952} from '../public/appearance-studio9952.js';
import {chromeTokens9952,applyVisual9952} from '../public/appearance9952.js';
import {palette530} from '../public/appearance530.js';
const palette=()=>palette530('#7b5935','light');
function harness(){
 const event={},style=new Map(),dock={innerHTML:''},preview={dataset:{},style:{setProperty:(k,v)=>style.set(k,v),getPropertyValue:k=>style.get(k)||''},querySelector:()=>dock},status={textContent:''};
 const frame={isConnected:true,width:1280,height:800,style:{},parentElement:{clientWidth:900,style:{}}};
 const root={innerHTML:'',isConnected:true,dataset:{},classList:{add(){}},querySelector:s=>s==='[data-preview-frame]'&&root.innerHTML.includes('data-preview-frame')?frame:s==='[data-status]'?status:null,addEventListener:(k,v)=>event[k]=v};
 let live=null,stored=null,failed=false;
 mountStudio9952(root,{profile:{theme:'burgundy',name:'Ana'},icon:k=>'<svg></svg>',themeList:[['burgundy','Borgoña'],['sage','Salvia']],fonts:[],backgrounds:[['original','Original'],['mist','Bruma']],palette,realPreview:(_frame,p)=>{live=structuredClone(p);applyVisual9952(preview,p,palette());},save:async p=>{if(failed)throw Error('Fallo de guardado');stored=structuredClone(p)},labels:{},uid:()=>1});
 const click=async dataset=>{const b={dataset,isConnected:true,textContent:''};await event.click({target:{closest:()=>b}})};
 const input=(path,value,type='range')=>event.input({target:{dataset:{field:path},type,value:String(value),checked:value,min:0,max:100,style:{setProperty(){}},parentElement:{querySelector:()=>({value:''})}}});
 return {root,preview,status,style,click,input,group:v=>event.change({target:{value:v,hasAttribute:k=>k==='data-group'}}),get live(){return live},get stored(){return stored},fail:()=>failed=true};
}
test('category selection is explicit, visual choices and live dock controls are wired, and save maintains selection',async()=>{
 const h=harness();assert.ok(!h.root.innerHTML.includes('class="k52-fields"'));assert.match(h.root.innerHTML,/k54-category-art/);assert.ok(!h.root.innerHTML.includes('data-preview-frame'));
 await h.click({section:'dock'});assert.match(h.root.innerHTML,/data-choice="appearance9952.dock.style"/);
 await h.click({choice:'appearance9952.dock.style',value:'minimal'});assert.equal(h.preview.dataset.k9952Dock,'minimal');
 h.input('appearance9952.dock.radius',23);h.input('appearance9952.dock.opacity',35);assert.equal(h.style.get('--k52-dock-radius'),'23px');assert.match(h.style.get('--k52-dock-bg'),/35%/);
 await h.click({studio:'apply'});assert.equal(h.stored.appearance9952.dock.radius,23);assert.match(h.root.innerHTML,/data-choice="appearance9952.dock.style"/);assert.equal(h.status.textContent,'Cambios aplicados y guardados');
 h.input('appearance9952.dock.radius',2);await h.click({studio:'cancel'});assert.equal(h.live.appearance9952.dock.radius,23);assert.equal(h.style.get('--k52-dock-radius'),'23px');
});
test('sidebar and surface controls apply to draft, save, and retain independent settings',async()=>{
 const h=harness();await h.click({section:'side'});h.input('appearance9952.side.width',310);assert.equal(h.style.get('--k271-sidebar-width'),'310px');await h.click({studio:'apply'});
 await h.click({section:'surface'});await h.group('home');assert.equal(h.stored.appearance9952.overrides.home,undefined);h.input('appearance9952.overrides.home.opacity',40);assert.equal(h.live.appearance9952.overrides.home.opacity,40);assert.match(h.style.get('--k52-home-bg'),/40%/);
 await h.click({studio:'apply'});assert.equal(h.stored.appearance9952.side.width,310);assert.equal(h.stored.appearance9952.overrides.home.opacity,40);assert.equal(h.stored.appearance9952.surface.opacity,100);
});
test('synchronized top opacity updates both bars; failed save is not reported successful',async()=>{
 const h=harness();await h.click({section:'top'});h.input('appearance9952.top.opacity',64);const t=chromeTokens9952(h.live,palette());assert.equal(t.topBg,t.sideBg);assert.match(t.topBg,/64%/);
 h.fail();await h.click({studio:'apply'});assert.equal(h.stored,null);assert.equal(h.status.textContent,'Fallo de guardado');
});
