// Safe, continuous walking lane above fixed controls; never snap through a control.
export function walkLane366(bounds,size,rects,viewportHeight,gap=10){
 const b={...bounds};for(const r of rects){if(r.width<=0||r.height<=0||r.bottom<viewportHeight*.45||r.right<=b.minX||r.left>=b.maxX+size)continue;const top=r.top-size-gap;if(top>=b.minY)b.maxY=Math.min(b.maxY,top);}
 return b;
}
export function gaitFrame366(clip,phase){if(!clip?.frames?.length)return 0;const t=((Number(phase)||0)%1+1)%1;return clip.frames[Math.min(clip.frames.length-1,Math.floor(t*clip.frames.length))];}
export function stepPhase366(phase,distance,size,species){const stride=({Hurón:.32,Mapache:.32,Camaleón:.22,Dinosaurio:.28,Cerbero:.32})[species]||.3;return ((phase+Math.max(0,distance)/Math.max(12,size*stride))%1+1)%1;}
export function navClearance366(height,rects){return Math.max(0,...rects.filter(r=>r.width>0&&r.height>0&&r.bottom>=height-40&&r.top>=height*.4).map(r=>Math.ceil(height-r.top)));}
