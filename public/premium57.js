// Input helpers shared by the canvas and inline boards. No device detection guesses.
export function pointerSamples(event){let samples=[];try{samples=event.getCoalescedEvents?.()||[];}catch{}return samples.length?samples:[event];}
export function appendSample(points,p,smoothing=0,limit=4000){if(points.length>=limit)return false;const last=points.at(-1);if(last&&Math.hypot(p.x-last.x,p.y-last.y)<.2&&Math.abs(p.p-last.p)<.03)return false;const a=Math.max(0,Math.min(.85,Number(smoothing)||0));points.push(last&&a?{x:p.x*(1-a)+last.x*a,y:p.y*(1-a)+last.y*a,p:p.p*(1-a)+last.p*a}:p);return true;}
export function trimHistory(history,cost,maxEntries=20,budget=220000){let total=history.reduce((n,x)=>n+cost(x),0);while(history.length>1&&(history.length>maxEntries||total>budget))total-=cost(history.shift());return history;}
export const inkCost=data=>(data?.strokes||data?.ink||[]).reduce((n,s)=>n+(s.points?.length||0),0);
export function normalizedPressure(e){return e.pointerType==='pen'&&Number.isFinite(e.pressure)?Math.min(1,Math.max(.05,e.pressure)):.5;}
