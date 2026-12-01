// Twelve illustrated poses. Movement is driven by travel distance, not wall time.
import {createAnimalRig} from './animal-rigs.js';
export const FRAME_COUNT=12,CELL_W=352,CELL_H=264,COLS=4;
export function cerberusPhase(phase,distance,width){return ((phase+Math.abs(distance)/Math.max(1,width*.42))%1+1)%1;}
export function cerberusFrame(mode,phase=0,progress=0){
 if(mode==='walk'||mode==='climb')return Math.floor(((phase%1+1)%1)*FRAME_COUNT);
 if(mode==='jump')return progress<.25?2:progress<.75?5:7;
 return 0;
}
export function cerberusRect(i){return [(i%COLS)*CELL_W,Math.floor(i/COLS)*CELL_H,CELL_W,CELL_H];}
export function createRealCerberus(container){
 const fallback=createAnimalRig(container,'Cerbero'),svg=container.firstElementChild;
 const canvas=document.createElement('canvas');canvas.className='ferret-sprite cerberus-sprite';canvas.width=CELL_W;canvas.height=CELL_H;canvas.hidden=true;canvas.setAttribute('aria-hidden','true');container.append(canvas);
 const ctx=canvas.getContext('2d'),atlas=new Image();let loaded=false,last=-1,requested=0;
 function draw(i){if(!loaded||last===i)return;ctx.clearRect(0,0,CELL_W,CELL_H);ctx.drawImage(atlas,...cerberusRect(i),0,0,CELL_W,CELL_H);last=i;canvas.dataset.frame=String(i);}
 atlas.onload=()=>{if(!ctx||atlas.naturalWidth!==CELL_W*COLS||atlas.naturalHeight!==CELL_H*3)return;loaded=true;draw(requested);svg.style.display='none';canvas.hidden=false;};
 atlas.src='assets/mascotas/cerbero-marcha.png';
 return {update(mode,phase,progress){canvas.dataset.pose=mode;requested=cerberusFrame(mode,phase,progress);if(loaded)draw(requested);else fallback.update(mode,phase,progress);}};
}
