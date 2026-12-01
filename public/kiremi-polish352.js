import {gaitFrame366} from './companion366.js';
import * as previous from './kiremi-redesign351.js';
import {LIFE_PETS} from './kiremi-life347.js';
const W=384,H=320;
const seq=(frames,ms,loop=false)=>({frames,ms,loop});
const common={idle:seq([0,1,2,3],[2300,260,180,450],true),walk:seq([4,5,6,7],[180,180,180,180],true)};
export const POLISH_ACTIONS={
 huron:{...common,sit:seq([8,9],[350,500]),groom:seq([9,10,11,10,11,10,9],[350,280,240,220,240,280,350]),sleep:seq([12,13],[500,600]),stretch:seq([14,15],[450,600]),look:seq([0,1,0],[350,300,350])},
 mapache:{...common,sit:seq([8],[500]),groom:seq([8,9,10,9,10,9,8],[350,300,300,250,300,300,450]),sleep:seq([11,12,13],[400,450,600]),stretch:seq([14],[600]),look:seq([0,2,0],[400,350,350])},
 camaleon:{...common,walk:seq([4,5,6,7],[300,300,300,300],true),sit:seq([8],[500]),look:seq([8,9,10,8],[500,450,450,500]),sleep:seq([12,13],[500,600]),wake:seq([13,14,15],[450,450,500]),groom:seq([10,11,10],[400,500,400])},
 dinosaurio:{...common,walk:seq([4,5,6,7],[240,240,240,240],true),sit:seq([8,9],[400,550]),yawn:seq([9,10,9],[450,500,450]),sleep:seq([11,12],[500,650]),wake:seq([12,13,14,15],[450,450,450,600]),look:seq([0,2,0],[350,350,500])}
};
export const actionLabels={...previous.actionLabels,idle:'Reposo y parpadeo',walk:'Caminata · prueba',sit:'Sentarse · poses',groom:'Aseo · prueba',sleep:'Dormir · transición corta',stretch:'Estirarse · poses',wake:'Despertar · prueba',yawn:'Bostezar · prueba'};
export const redesignEnabled=(p={},species=p.pet)=>previous.redesignEnabled(p,species)||Object.hasOwn(LIFE_PETS,species)&&p.petArt347==='redesign351';
const old=p=>p?.petArt347==='redesign351';
export const redesignActions=(species,p)=>old(p)?previous.redesignActions(species):POLISH_ACTIONS[LIFE_PETS[species]]||{};
export const redesignAsset=(species,kind='portrait',p)=>old(p)?previous.redesignAsset(species,kind):Object.hasOwn(LIFE_PETS,species)?`assets/mascotas/polish-${LIFE_PETS[species]}-${kind==='atlas'?'atlas':'portrait'}.png`:null;
export const frameRect=i=>[i%4*W,Math.floor(i/4)*H,W,H];
export function frameAt(a,elapsed,reduced=false){if(!a)return 0;if(reduced)return a.frames[0];let t=Math.max(0,Number(elapsed)||0);const total=a.ms.reduce((x,y)=>x+y,0);if(a.loop)t%=total;for(let i=0;i<a.frames.length;i++){if(t<a.ms[i])return a.frames[i];t-=a.ms[i];}return a.frames.at(-1);}
function renderer(canvas,species){canvas.width=W;canvas.height=H;const ctx=canvas.getContext('2d'),atlas=new Image();let ready=false,last=-1,wanted=0;function draw(){if(!ctx||!ready||last===wanted)return;ctx.clearRect(0,0,W,H);ctx.drawImage(atlas,...frameRect(wanted),0,0,W,H);last=wanted;canvas.dataset.frame=String(wanted);}atlas.onload=()=>{ready=true;draw();};atlas.src=redesignAsset(species,'atlas');return i=>{wanted=i;draw();};}
export function createRedesignPet(container,species,p){if(old(p))return previous.createRedesignPet(container,species);container.replaceChildren();const canvas=document.createElement('canvas');canvas.className='ferret-sprite k351-sprite';canvas.setAttribute('aria-hidden','true');container.append(canvas);const draw=renderer(canvas,species),actions=redesignActions(species);let current='',start=0;return{update(pose,phase=0){const now=performance.now();if(pose!==current){current=pose;start=now;}const freeze=pose==='still'||matchMedia('(prefers-reduced-motion: reduce)').matches;draw(!freeze&&['walk','climb','jump'].includes(pose)?gaitFrame366(actions.walk,phase):frameAt(actions[pose]||actions.idle,now-start,freeze));}};}
let ticket=0,raf=0;
export function previewRedesign(species,action,canvas,p){cancelAnimationFrame(raf);const run=++ticket;if(old(p))return previous.previewRedesign(species,action,canvas);const a=redesignActions(species)[action];if(!canvas||!a)return;const draw=renderer(canvas,species),start=performance.now(),duration=a.ms.reduce((x,y)=>x+y,0);function step(now){if(run!==ticket||!canvas.isConnected||canvas.dataset.action!==action)return;const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;draw(frameAt(a,now-start,reduced));if(!reduced&&now-start<(a.loop?duration*4:duration))raf=requestAnimationFrame(step);}step(start);}
