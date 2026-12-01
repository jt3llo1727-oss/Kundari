// Kiremi Life: local transparent raster animation, with legacy renderer as fallback.
export const LIFE_PETS=Object.freeze({'Hurón':'huron','Mapache':'mapache','Camaleón':'camaleon','Dinosaurio':'dinosaurio'});
export const LIFE_WIDTH=358,LIFE_HEIGHT=250,LIFE_FRAMES=12;
export const lifeEnabled=(profile={},species=profile.pet)=>Object.hasOwn(LIFE_PETS,species)&&profile.petArt347!=='classic';
export const lifeAsset=(species,kind='portrait')=>Object.hasOwn(LIFE_PETS,species)?`assets/mascotas/life-${LIFE_PETS[species]}-${kind==='walk'?'walk':'portrait'}.png`:null;
export function lifeFrame(pose,phase=0){return pose==='walk'?Math.floor(((Number.isFinite(phase)?phase%1+1:1)%1)*LIFE_FRAMES):pose==='react'?5:0;}
export function lifeRect(i){i=Math.max(0,Math.min(11,Math.floor(Number(i)||0)));return [i%4*LIFE_WIDTH,Math.floor(i/4)*LIFE_HEIGHT,LIFE_WIDTH,LIFE_HEIGHT];}
export function lifePhase(phase,distance,width,species){const stride=({'Hurón':.48,'Mapache':.45,'Camaleón':.35,'Dinosaurio':.43})[species]||.45;return ((phase+Math.abs(distance)/Math.max(1,width*stride))%1+1)%1;}
export function createLifePet(container,species,fallback){
 const legacy=fallback();const old=[...container.children];const canvas=document.createElement('canvas');canvas.className='ferret-sprite life347-sprite';canvas.width=LIFE_WIDTH;canvas.height=LIFE_HEIGHT;canvas.hidden=true;canvas.setAttribute('aria-hidden','true');container.append(canvas);
 const ctx=canvas.getContext('2d'),atlas=new Image();let loaded=false,last=-1,wanted=0;
 function draw(){if(!loaded||last===wanted)return;ctx.clearRect(0,0,LIFE_WIDTH,LIFE_HEIGHT);ctx.drawImage(atlas,...lifeRect(wanted),0,0,LIFE_WIDTH,LIFE_HEIGHT);last=wanted;canvas.dataset.frame=String(wanted);}
 atlas.onload=()=>{if(!ctx||atlas.naturalWidth!==4*LIFE_WIDTH||atlas.naturalHeight!==3*LIFE_HEIGHT)return;loaded=true;draw();old.forEach(e=>e.style.display='none');canvas.hidden=false;};atlas.src=lifeAsset(species,'walk');
 return {update(pose,phase,progress){wanted=lifeFrame(pose,phase);if(loaded)draw();else legacy?.update(pose,phase,progress);}};
}
