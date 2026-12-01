// Raster artwork: 12 distinct side-view poses, aligned to a common ground line.
import {createFerretRig} from './ferret-rig.js';
export const FRAME_COUNT=12, CELL_W=376, CELL_H=160, COLS=4;
export function spritePhaseAfterDistance(phase,distance,width){return ((phase+Math.abs(distance)/Math.max(1,width*.40))%1+1)%1;}
export function spriteFrame(mode,phase=0,progress=0){
 if(mode==='walk'||mode==='climb')return Math.min(FRAME_COUNT-1,Math.floor(((phase%1+1)%1)*FRAME_COUNT));
 if(mode==='jump')return progress<.22?3:progress<.78?8:1;
 return 0; // standing pause, not a dedicated sleeping illustration
}
export function spriteRect(index){return [(index%COLS)*CELL_W,Math.floor(index/COLS)*CELL_H,CELL_W,CELL_H];}
export function createRealFerret(container){
 const fallback=createFerretRig(container);
 const svg=container.firstElementChild;
 const canvas=document.createElement('canvas');canvas.className='ferret-sprite';canvas.width=CELL_W;canvas.height=CELL_H;canvas.setAttribute('aria-hidden','true');canvas.hidden=true;container.append(canvas);
 const ctx=canvas.getContext('2d');const atlas=new Image();let loaded=false,last=-1,requested=0;
 function draw(index){if(!loaded||index===last)return;ctx.clearRect(0,0,CELL_W,CELL_H);ctx.drawImage(atlas,...spriteRect(index),0,0,CELL_W,CELL_H);last=index;}
 atlas.onload=()=>{if(!ctx||atlas.naturalWidth!==CELL_W*COLS||atlas.naturalHeight!==CELL_H*3)return;loaded=true;draw(requested);svg.style.display='none';canvas.hidden=false;};
 atlas.src='assets/mascotas/huron-marcha.png';
 return {update(mode,phase,progress){requested=spriteFrame(mode,phase,progress);if(loaded){draw(requested);canvas.dataset.frame=String(requested);}else fallback.update(mode,phase,progress);}};
}
