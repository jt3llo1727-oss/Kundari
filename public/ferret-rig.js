// Kiremi: articulated original SVG, independent joints; no raster bouncing.
const TAU=Math.PI*2;
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const f=n=>Number(n.toFixed(2));
// Four-beat lateral walk. Feet in stance travel backwards at exactly the
// speed of the body in world coordinates. Each foot recovers independently.
export const FERRET_STRIDE=44, FERRET_DUTY=.72, FERRET_VIEW_WIDTH=240;
export function ferretPhaseAfterDistance(phase,distance,renderWidth){
  return ((phase+Math.abs(distance)*FERRET_VIEW_WIDTH/Math.max(1,renderWidth)*FERRET_DUTY/FERRET_STRIDE)%1+1)%1;
}
export function ferretPose(mode='idle',phase=0,progress=0){
  const t=((phase%1)+1)%1,p=clamp(progress,0,1),walk=mode==='walk'||mode==='climb';
  const sleeping=mode==='sleep',jump=mode==='jump',hop=Math.sin(Math.PI*p);
  const wave=walk?Math.sin(TAU*t):0;
  const crouch=sleeping?13:jump?3*hop:0;
  const tilt=walk?.022*wave:0;
  const hips=[{x:76,y:91,offset:.5,far:true,front:false},{x:163,y:91,offset:.25,far:true,front:true},{x:72,y:94,offset:0,far:false,front:false},{x:159,y:94,offset:.75,far:false,front:true}];
  const legs=hips.map(h=>{const q=(t+h.offset)%1,stance=q<FERRET_DUTY;
    let dx=0,lift=0;
    if(walk){const u=clamp((q-FERRET_DUTY)/(1-FERRET_DUTY),0,1);dx=stance?FERRET_STRIDE/2-FERRET_STRIDE*q/FERRET_DUTY:-FERRET_STRIDE/2+FERRET_STRIDE*u*u*(3-2*u);lift=stance?0:9*Math.sin(Math.PI*u)**2;}
    if(jump){dx=(h.front?1:-1)*15*hop;lift=17*hop;}
    if(sleeping){dx=h.front?-10:13;lift=0;}
    const hip=[h.x,h.y+crouch+tilt*(h.x-120)],foot=[h.x+dx+(h.front?3:0),125-(h.far?5:0)-lift];
    const vx=foot[0]-hip[0],vy=foot[1]-hip[1],d=Math.hypot(vx,vy)||1;
    const bend=Math.min(13,Math.sqrt(Math.max(0,20**2-(d/2)**2)))*(h.front?-1:1);
    const knee=[(hip[0]+foot[0])/2+vy/d*bend,(hip[1]+foot[1])/2-vx/d*bend];
    return {...h,hip:hip.map(f),knee:knee.map(f),foot:foot.map(f),planted:walk&&stance};});
  return {legs,crouch:f(crouch),tilt,headAngle:f(sleeping?12:jump?-13*hop:mode==='react'?-8*Math.sin(TAU*t):walk?1.5*Math.sin(TAU*t+.7):1.2*Math.sin(TAU*t)),tailAngle:f(sleeping?-7:jump?12*hop:4*Math.sin(TAU*t-.7)),closed:sleeping||(mode==='idle'&&t>.94),rotation:mode==='climb'?-90:0};
}
export function legPath(leg){const [hx,hy]=leg.hip,[kx,ky]=leg.knee,[fx,fy]=leg.foot;return `M${hx} ${hy} Q${(hx+kx)/2} ${(hy+ky)/2} ${kx} ${ky} Q${kx} ${fy-3} ${fx} ${fy}`;}
export const rigMarkup=`<svg class="ferret-rig" viewBox="0 0 240 145" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><defs><linearGradient id="kr-fur" x2="30%" y2="100%"><stop stop-color="#f6dfc3"/><stop offset="1" stop-color="#c9a084"/></linearGradient><linearGradient id="kr-mask" x2="0%" y2="100%"><stop stop-color="#89614f"/><stop offset="1" stop-color="#4d302b"/></linearGradient></defs><g data-rig="whole" stroke="#50312c" stroke-linejoin="round" stroke-linecap="round"><g data-rig="tail"><path d="M74 79 C48 75 38 93 7 89 C0 88 0 82 9 79 C32 74 36 64 49 63 C60 61 68 64 78 66" fill="#8b634e" stroke-width="2.6"/><path d="M7 89 Q28 89 40 82 Q24 83 9 79 Q0 82 7 89" fill="#624033" stroke="none"/></g><g data-rig="farlegs"></g><g data-rig="trunk"><path d="M51 78 C51 48 80 44 103 53 C124 61 145 53 162 51 C177 49 188 61 182 80 C179 98 156 102 132 99 C107 95 86 107 67 99 C56 95 50 88 51 78Z" fill="url(#kr-fur)" stroke-width="2.7"/><path d="M58 79 Q56 57 78 53 Q91 68 88 98 Q70 104 60 90Z" fill="#805b4b" stroke="none"/><path d="M101 56 Q123 65 148 55 L157 72 Q137 77 120 68Z" fill="#e9c7a6" stroke="none"/><path d="M93 92 Q119 83 143 94" fill="none" stroke="#b98d73" stroke-width="1.5"/></g><g data-rig="nearlegs"></g><g data-rig="head"><path d="M156 54 Q146 29 167 31 L180 42 Q194 35 207 49 L224 65 Q233 70 222 78 Q211 91 185 86 L170 79Z" fill="#f3ddbd" stroke-width="2.5"/><path d="M161 45 Q145 34 151 27 Q159 19 170 30 L179 38" fill="#edc7a7" stroke-width="2.4"/><path d="M160 39 Q150 32 156 29 Q162 27 170 39" fill="#ab6866" stroke="none"/><path d="M166 49 Q184 38 201 52 Q208 59 203 68 Q189 76 174 66Z" fill="url(#kr-mask)" stroke="none"/><path d="M201 69 Q215 60 225 68 Q231 78 213 82 Q201 81 195 78" fill="#ffecd2" stroke="none"/><path d="M222 66 Q232 65 232 71 Q229 77 224 73Z" fill="#63382e" stroke-width="1.2"/><path d="M221 76 Q216 80 210 77" fill="none" stroke-width="1.3"/><g data-rig="eye"><ellipse cx="189" cy="56" rx="8" ry="9" fill="#35241f" stroke="#3f2923" stroke-width="1"/><circle cx="191" cy="53" r="2.7" fill="#fff5df" stroke="none"/></g><path data-rig="closedeye" d="M181 57 Q188 61 196 56" fill="none" stroke-width="2.3" display="none"/><ellipse cx="189" cy="56" rx="13" ry="12" fill="none" stroke="#813d38" stroke-width="2"/><path d="M202 55 L215 59 M176 53 L163 47" fill="none" stroke="#813d38" stroke-width="2"/><path d="M165 73 Q180 85 193 84 L188 94 Q174 101 158 87 L150 95 L151 76Z" fill="#702c32" stroke-width="2"/><path d="M153 83 L137 91 L140 78 L152 76" fill="#8f3b3e" stroke-width="1.8"/><circle cx="178" cy="90" r="2.2" fill="#e8c28d" stroke="none"/></g></g></svg>`;
const NS='http://www.w3.org/2000/svg';
export function createFerretRig(container){container.innerHTML=rigMarkup;const svg=container.firstElementChild,part=k=>svg.querySelector(`[data-rig="${k}"]`);const legs=[];
  for(let i=0;i<4;i++){const g=document.createElementNS(NS,'g');const outer=document.createElementNS(NS,'path'),inner=document.createElementNS(NS,'path'),paw=document.createElementNS(NS,'ellipse');outer.setAttribute('fill','none');outer.setAttribute('stroke-width','12');inner.setAttribute('fill','none');inner.setAttribute('stroke-width','8.5');inner.setAttribute('stroke',i<2?'#6c493b':'#926a52');paw.setAttribute('rx','7');paw.setAttribute('ry','3.3');paw.setAttribute('fill',i<2?'#604035':'#7e5644');paw.setAttribute('stroke-width','2');g.append(outer,inner,paw);part(i<2?'farlegs':'nearlegs').append(g);legs.push({outer,inner,paw});}
  function update(mode,phase,progress){const pose=ferretPose(mode,phase,progress);for(let i=0;i<4;i++){const l=pose.legs[i],g=legs[i];const d=legPath(l);g.outer.setAttribute('d',d);g.inner.setAttribute('d',d);g.paw.setAttribute('cx',l.foot[0]+3);g.paw.setAttribute('cy',l.foot[1]);}part('trunk').setAttribute('transform',`matrix(1 ${pose.tilt} 0 .76 0 ${31+pose.crouch-120*pose.tilt})`);part('head').setAttribute('transform',`translate(0 ${13+pose.crouch+44*pose.tilt}) rotate(${pose.headAngle} 164 75) translate(164 75) scale(.84) translate(-164 -75)`);part('tail').setAttribute('transform',`translate(0 ${13+pose.crouch-45*pose.tilt}) rotate(${pose.tailAngle} 75 73)`);part('eye').setAttribute('display',pose.closed?'none':'inline');part('closedeye').setAttribute('display',pose.closed?'inline':'none');svg.dataset.pose=mode;}
  update('idle',0,0);return {update,svg};
}
