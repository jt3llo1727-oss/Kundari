// Independent navigation presentation and companion obstacle avoidance.
export function dockStyle363(value){return value==='floating'?'floating':'continuous';}
export function avoidObstacles363(x,y,size,bounds,rects,gap=8){
 const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));const fits=(a,b)=>rects.every(r=>a+size+gap<=r.left||a>=r.right+gap||b+size+gap<=r.top||b>=r.bottom+gap);
 x=clamp(x,bounds.minX,bounds.maxX);y=clamp(y,bounds.minY,bounds.maxY);if(fits(x,y))return{x,y};
 const xs=[x,bounds.minX,bounds.maxX,...rects.flatMap(r=>[r.left-size-gap,r.right+gap])],ys=[y,bounds.minY,bounds.maxY,...rects.flatMap(r=>[r.top-size-gap,r.bottom+gap])];
 const candidates=xs.flatMap(a=>ys.map(b=>({x:clamp(a,bounds.minX,bounds.maxX),y:clamp(b,bounds.minY,bounds.maxY)}))).filter(p=>fits(p.x,p.y));
 candidates.sort((a,b)=>Math.abs(a.x-x)*1.25+Math.abs(a.y-y)-Math.abs(b.x-x)*1.25-Math.abs(b.y-y));return candidates[0]||{x,y,blocked:true};
}
