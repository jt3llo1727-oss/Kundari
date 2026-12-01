import {gaitFrame366} from './companion366.js';
// 2D motion runtime. It preserves a single silhouette per frame: no crossfading limbs.
import * as refined from './kiremi-polish352.js';
import {LIFE_PETS} from './kiremi-life347.js';
const W=384,H=320,GROUND=304;
const prior=p=>p?.petArt347==='refined352'?{...p,petArt347:'redesign'}:p;
export const naturalEnabled=(p={},species=p.pet)=>Object.hasOwn(LIFE_PETS,species)&&(!p.petArt347||p.petArt347==='redesign');
export const redesignEnabled=(p={},species=p.pet)=>naturalEnabled(p,species)||refined.redesignEnabled(prior(p),species);
export const redesignAsset=(species,kind,p)=>refined.redesignAsset(species,kind,prior(p));
export const actionLabels={...refined.actionLabels,auto:'Compañía natural',pause:'Pausar',idle:'Respirar y parpadear',walk:'Caminar (prueba)',sleep:'Descansar',wake:'Despertar (prueba)'};
const clip=(frames,ms,loop=false)=>({frames,ms,loop});
export function clipsFor(species){const a=refined.redesignActions(species);if(!a.idle)return {};const wake=a.wake||clip([...a.sleep.frames].reverse(),[...a.sleep.ms].reverse());return {...a,idle:clip([0,1,2,3,0],[3800,180,130,180,3300],true),wake};}
export const redesignActions=(species,p={})=>naturalEnabled(p,species)?{auto:true,...clipsFor(species),pause:true}:refined.redesignActions(species,prior(p));
export const duration=a=>a?.ms?.reduce((x,y)=>x+y,0)||0;
export const breath=(elapsed,species,sleep=false)=>{const period=({Hurón:2500,Mapache:3100,Camaleón:3800,Dinosaurio:3300})[species]||3200;return (Math.sin(2*Math.PI*elapsed/(sleep?period*1.5:period)-Math.PI/2)+1)/2*(sleep?1.4:1.8);};
// Feet and bottom 26% remain fixed. Only the upper silhouette moves by <=1.8 pixels.
export function warpedY(y,amount){const t=Math.max(0,Math.min(1,(GROUND*.74-y)/(GROUND*.74)));return y-amount*t*t*(3-2*t);}
export function createMotionClock(species,{energy='Natural'}={}){
 const clips=clipsFor(species);let state='idle',elapsed=0,last=null,slot=0,paused=false;
 const delay=()=>({Tranquilo:10500,Natural:7500,Juguetón:5200}[energy]||7500);
 const hold=()=>state==='idle'?delay():state==='sleep'?duration(clips.sleep)+10500:duration(clips[state]);
 function next(){if(state==='idle'){state=slot++%2===0?(species==='Hurón'||species==='Mapache'?'groom':'look'):'sleep';}else if(state==='sleep')state='wake';else state='idle';elapsed=0;}
 return {advance(now,freeze=false){if(!Number.isFinite(now))now=last??0;let dt=last===null||paused||freeze?0:Math.max(0,Math.min(100,now-last));last=now;paused=freeze;if(!freeze){elapsed+=dt;if(elapsed>=hold())next();}const a=clips[state]||clips.idle;return {state,frame:refined.frameAt(a,elapsed),amount:freeze?0:((state==='idle'||state==='sleep'&&elapsed>=duration(a))?breath(elapsed,species,state==='sleep'):0),elapsed};},setEnergy(v){energy=v;},reset(){state='idle';elapsed=0;last=null;slot=0;paused=false;}};
}
function renderer(canvas,species){canvas.width=W;canvas.height=H;const ctx=canvas.getContext('2d');const atlas=new Image(),buffer=document.createElement('canvas');buffer.width=W;buffer.height=H;const b=buffer.getContext('2d');let ready=false,last=-1,drawn=-1,amountBefore=-1,wanted={frame:0,amount:0,state:'idle'};
 function paint(){if(!ready||!ctx||!b)return;const {frame,amount=0,state}=wanted;if(last!==frame){b.clearRect(0,0,W,H);b.drawImage(atlas,...refined.frameRect(frame),0,0,W,H);last=frame;}const amp=Math.round(amount*10)/10;canvas.dataset.pose=state;if(drawn===frame&&amp===amountBefore)return;ctx.clearRect(0,0,W,H);if(!amp)ctx.drawImage(buffer,0,0);else for(let y=0;y<H;y+=8){const end=Math.min(y+8,H),a=warpedY(y,amp),z=warpedY(end,amp);ctx.drawImage(buffer,0,y,W,end-y,0,a,W,z-a+.08);}drawn=frame;amountBefore=amp;canvas.dataset.frame=String(frame);canvas.dataset.pose=state;}
 atlas.onload=()=>{ready=true;paint();};atlas.src=redesignAsset(species,'atlas');return s=>{wanted=s;paint();};
}
export function createRedesignPet(container,species,p={}){if(!naturalEnabled(p,species))return refined.createRedesignPet(container,species,prior(p));container.replaceChildren();const canvas=document.createElement('canvas');canvas.className='ferret-sprite k351-sprite';canvas.setAttribute('aria-hidden','true');container.append(canvas);const draw=renderer(canvas,species),clock=createMotionClock(species,{energy:p.petEnergy});let wasLook=false,lookStart=0,lastDraw=0;return {update(pose,phase=0){const now=performance.now(),freeze=pose==='still'||matchMedia('(prefers-reduced-motion: reduce)').matches;const moving=['walk','climb','jump'].includes(pose)&&!freeze;const sample=moving?{state:pose,frame:gaitFrame366(clipsFor(species).walk,phase),amount:0}:clock.advance(now,freeze||pose==='look');if(moving)clock.advance(now,true);if(pose==='look'&&!freeze){if(!wasLook)lookStart=now;const a=clipsFor(species).look;draw({state:'look',frame:refined.frameAt(a,now-lookStart),amount:0});wasLook=true;return;}wasLook=false;if(freeze||now-lastDraw>=33){lastDraw=now;draw(sample);}},setEnergy:v=>clock.setEnergy(v)};}
let ticket=0,raf=0;
export function previewRedesign(species,action,canvas,p={}){cancelAnimationFrame(raf);const token=++ticket;if(!naturalEnabled(p,species))return refined.previewRedesign(species,action,canvas,prior(p));if(!canvas||action==='pause')return;const draw=renderer(canvas,species),clock=createMotionClock(species,{energy:p.petEnergy}),a=clipsFor(species)[action];if(action!=='auto'&&!a)return;let start=null,last=0;function step(now){if(token!==ticket||!canvas.isConnected||canvas.dataset.action!==action)return;start??=now;const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;const time=now-start;if(reduced||now-last>=33||time===0){last=now;const sample=action==='auto'?clock.advance(now,reduced):{state:action,frame:refined.frameAt(a,time,reduced),amount:!reduced&&(action==='idle'||action==='sleep'&&time>=duration(a))?breath(time,species,action==='sleep'):0};draw(sample);}if(!reduced&&(action==='auto'||time<(a.loop?duration(a)*3:duration(a)+(action==='sleep'?7000:100))))raf=requestAnimationFrame(step);}step(performance.now());}
