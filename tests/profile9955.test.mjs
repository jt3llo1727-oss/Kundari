import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const app=readFileSync('public/app.js','utf8'),css=readFileSync('public/styles.css','utf8');
const section=app.split('function refineProfile9955(root){')[1].split('function refineApproved9954')[0];
test('normal profile has isolated vertical layout, real edit and protected logout',()=>{
 assert.match(section,/const founder=isFounder997\(\)/);
 assert.match(section,/Guardar cambios/);
 assert.match(section,/await persist\(\)/);
 assert.match(section,/Vista previa local/);
 assert.match(section,/cloudWork576/);
 assert.match(css,/#k287-profile\.p52-profile \.p52-stack\{[\s\S]*?width:100%!important;max-width:100%!important;min-width:0!important/);
 assert.match(css,/\.p52-money\{[^}]*text-align:center/);
 assert.match(css,/\.p52-actions\{[^}]*repeat\(2,minmax\(0,1fr\)\)/);
});
test('profile period selector shared by activity and history and no invented public link',()=>{
 assert.match(section,/Este trimestre/);
 assert.match(section,/header\('Movimientos','history',period\(\)\)/);
 assert.match(section,/header\('Tu actividad','chart',period\(\)\)/);
 assert.match(section,/No se ha generado un enlace público/);
 assert.doesNotMatch(section,/Mis ingresos y concentración/);
});
test('profile frame overrides custom settings surface and cards remain distinct',()=>{
 assert.match(css,/body\[data-view=settings\]\[data-theme\]\[data-appearance\] \.main \.k316-settings>#k287-profile\.p52-profile,[\s\S]*?background:transparent!important/);
 assert.match(css,/#k287-profile\.p52-profile \.p52-stack,\.p52-dialog\{\s*--p52-card:#fff;--p52-tint:var\(--p52-card\)/);
 assert.match(css,/--p52-gold:var\(--panelAccent,var\(--accent\)\)/);
 assert.match(css,/--p52-border:color-mix\(in srgb,var\(--p52-gold\)/);
 assert.match(css,/\.p52-stack>\.p52-card\{[^}]*border:1px solid var\(--p52-border\)!important/);
 assert.doesNotMatch(css,/--p52-frame:|--p52-gold:#98732f/);
 assert.match(css,/\.p52-stack>\.p52-card\{\s*background:var\(--p52-card\)!important/);
 assert.match(section,/p52-period-wrap/);
 assert.match(section,/p52-account-row/);
 assert.match(section,/profile\.username531\|\|''/);
 assert.match(section,/\['qr','Código QR','qr'\]/);
});

test('approved profile header, inline currency, theme tinted outlined tiles and responsive width',()=>{
 assert.match(section,/KUNDARI · PERFIL/);
 assert.match(section,/Tu identidad, actividad y creaciones/);
 assert.match(section,/class="p54-amount"><strong>\$0\.00<\/strong><small>MXN<\/small>/);
 assert.match(section,/class="p54-user-field"/);
 assert.match(css,/\.p54-amount\{display:flex;align-items:baseline/);
 assert.match(css,/\.p52-grid \.p52-tile[^{}]*\{[^}]*background:var\(--p52-card\)!important;border:1px solid var\(--p52-border\)/);
 assert.match(css,/--p52-tint:color-mix\(in srgb,var\(--p52-gold\)/);
 assert.match(css,/body\[data-appearance=dark\] \.p52-dialog\{--p52-card:var\(--panel\)/);
 assert.match(css,/\.main:has\(#k287-profile\.p52-profile:not\(\[hidden\]\)\)/);
});

test('all plans use centered photo alone, separate account identity and balanced actions',()=>{
 assert.match(section,/avatar.removeAttribute\('data-frame9953'\)/);
 assert.match(section,/class="p55-avatar-zone">.*avatar.outerHTML.*?<\/div><div class="p55-person">/);
 assert.match(section,/class="p55-username"/);
 assert.match(section,/class="p55-tools"/);
 assert.match(css,/\.p55-tools\{[\s\S]*?grid-template-columns:repeat\(3,minmax\(0,1fr\)\)/);
 assert.match(css,/\.p55-avatar-zone \.r460-avatar.p55-avatar\{[\s\S]*?animation:none!important/);
});
test('founder cards gated by the authenticated role; private admin calls and unavailable values',()=>{
 assert.match(section,/const founderCards=founder\?/);
 assert.match(section,/if\(!founder\|\|!isFounder997\(\)\)return/);
 assert.match(section,/await founder546\(/);
 assert.match(section,/mountFinance950/);
 assert.match(section,/No disponible/);
 assert.match(section,/Mi centro de fundadora/);
 assert.match(section,/Finanzas de Kundari/);
 assert.match(section,/Mi espacio personal/);
 assert.match(app,/async function founder546[\s\S]*?accountRequest\('founder\/overview','POST',\{secret:input.value\}\)/);
});

test('profile render keeps founder controls exclusive and every header action separate',async()=>{
 const {runInNewContext}=await import('node:vm');
 for(const founder of [false,true]){
  const avatar={outerHTML:'<div class="r460-avatar">K</div>',removeAttribute(){},classList:{add(){}}};
  const activity={querySelector(){return {value:'Este mes',onchange:null}},querySelectorAll(){return []}};
  const stack={onclick:null};
  const p={children:[],classList:{remove(){},add(){}},append(){},querySelector(s){return s==='.r460-avatar'?avatar:s==='#p52-activity'?activity:s==='.p52-stack'?stack:null;}};
  const modal={addEventListener(){},removeEventListener(){}};
  const state={profile:{name:'Persona',username531:'persona',role:'Estudiante'},notes:[],cards:[]};
  runInNewContext('function refineProfile9955(root){'+section+';refineProfile9955(root)',{root:{querySelector:()=>p},isFounder997:()=>founder,state,modal,sessionInfo574:{account:{email:'test@example.invalid'}},esc:String});
  assert.match(p.innerHTML,/p55-avatar-zone/);
  assert.match(p.innerHTML,/data-p52="edit"/);
  assert.match(p.innerHTML,/data-p52="share"/);
  assert.match(p.innerHTML,/data-p52="more"/);
  assert.equal(p.innerHTML.includes('Mi centro de fundadora'),founder);
  assert.equal(p.innerHTML.includes('@Kundari.ceo'),founder);
  assert.equal(p.innerHTML.includes('@persona'),!founder);
 }
});
