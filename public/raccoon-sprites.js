// Mapache: doce fotogramas alineados a una misma línea de suelo.
export const FRAME_COUNT=12,CELL_W=352,CELL_H=184,COLS=4;
export function raccoonPhase(phase,distance,width){return ((phase+Math.abs(distance)/Math.max(1,width*.38))%1+1)%1;}
export function raccoonFrame(mode,phase=0,progress=0){if(mode==='walk'||mode==='climb')return Math.floor(((phase%1+1)%1)*FRAME_COUNT);if(mode==='jump')return progress<.25?2:progress<.75?5:7;return 0;}
export function raccoonRect(i){return [(i%COLS)*CELL_W,Math.floor(i/COLS)*CELL_H,CELL_W,CELL_H];}
export function createRealRaccoon(container){
 container.replaceChildren();const fallback=document.createElement('img');fallback.src='assets/mascotas/mapache.png';fallback.alt='';fallback.draggable=false;fallback.className='ferret-sprite';container.append(fallback);
 const canvas=document.createElement('canvas');canvas.className='ferret-sprite raccoon-sprite';canvas.width=CELL_W;canvas.height=CELL_H;canvas.hidden=true;canvas.setAttribute('aria-hidden','true');container.append(canvas);
 const ctx=canvas.getContext('2d'),atlas=new Image();let loaded=false,last=-1,requested=0;
 function draw(i){if(!loaded||last===i)return;ctx.clearRect(0,0,CELL_W,CELL_H);ctx.drawImage(atlas,...raccoonRect(i),0,0,CELL_W,CELL_H);last=i;canvas.dataset.frame=String(i);}
 atlas.onload=()=>{if(!ctx||atlas.naturalWidth!==CELL_W*COLS||atlas.naturalHeight!==CELL_H*3)return;loaded=true;draw(requested);fallback.hidden=true;canvas.hidden=false;};
 atlas.src='assets/mascotas/mapache-marcha.png';
 return {update(mode,phase,progress){requested=raccoonFrame(mode,phase,progress);if(loaded)draw(requested);}};
}
