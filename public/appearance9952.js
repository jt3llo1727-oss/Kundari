import {readableInk,colorOK,contrast} from './personalization.js';
import {mix530} from './appearance530.js';
import {backdrop315,backdropCss315} from './personal315.js';
import {appearance,paperGuide} from './creative.js';

const choice=(v,values,fallback)=>values.includes(v)?v:fallback;
const number=(v,min,max,fallback)=>v==null||v===''||!Number.isFinite(Number(v))?fallback:Math.max(min,Math.min(max,Number(v)));
const color=v=>colorOK(v)?v:'auto';
export const topStyles9952=['uniform','floating','soft','glass','minimal','gradient'];
export const sideStyles9952=['uniform','floating','glass','minimal','compact','expanded'];
export const dockStyles9952=['classic','floating','glass','minimal'];
export const surfaceStyles9952=['classic','soft','glass','outline','raised','minimal','translucent','transparent','personalized'];
export const surfaceGroups9952=['home','widgets','panels','buttons','menus','dialogs','chat','settings','info'];
export const navigationIds9952=['home','spaces','audio','workspace','study','learning','agenda','focus','market','help','settings'];
const defaultDock=['home','spaces','study','agenda'];
const order=(raw,base)=>[...new Set([...(Array.isArray(raw)?raw.filter(x=>base.includes(x)):[]),...base])];
function chrome(raw={},styles,def){raw=raw||{};return {style:choice(raw.style,styles,def),color:color(raw.color),opacity:number(raw.opacity,0,100,100),blur:number(raw.blur,0,24,12),radius:number(raw.radius,0,28,12),border:number(raw.border,0,3,0),shadow:number(raw.shadow,0,24,0),height:number(raw.height,44,76,52),width:number(raw.width,200,340,260),icon:number(raw.icon,18,28,22),labels:raw.labels!==false,gap:number(raw.gap,0,12,4),gradient:number(raw.gradient,0,35,15)};}
function surface(raw={}){raw=raw||{};return {style:choice(raw.style,surfaceStyles9952,'classic'),finish:choice(raw.finish,['transparent','glass','semi','solid'],'solid'),opacity:number(raw.opacity,0,100,100),color:color(raw.color),blur:number(raw.blur,0,24,12),border:number(raw.border,0,3,1),borderColor:color(raw.borderColor),radius:number(raw.radius,0,28,14),shadow:number(raw.shadow,0,24,5),gap:number(raw.gap,0,24,12)};}
export function prefs9952(raw={},legacy={}){
 raw=raw||{};const dock=chrome(raw.dock,dockStyles9952,legacy.dockStyle363==='floating'?'floating':'classic');
 return {sync:raw.sync!==false,top:chrome(raw.top,topStyles9952,'uniform'),side:chrome(raw.side||{width:legacy.sidebarWidth271,labels:legacy.sidebarMode!=='icons',style:legacy.sidebarMode==='compact'?'compact':'uniform'},sideStyles9952,'uniform'),dock:{...dock,ids:order(raw.dock?.ids||legacy.dock537?.ids,defaultDock.concat(navigationIds9952)).slice(0,4),labels:raw.dock?.labels??legacy.dock537?.labels??false},sideOrder:order(raw.sideOrder,navigationIds9952),surfaceEnabled:raw.surfaceEnabled??Boolean(raw.surface),surface:surface(raw.surface),overrides:Object.fromEntries(surfaceGroups9952.filter(k=>raw.overrides?.[k]).map(k=>[k,surface(raw.overrides[k])])),density:choice(raw.density,['compact','normal','large'],legacy.uiDensity||'normal'),icons:choice(raw.icons,['line','filled','duotone','rounded','fine','geometric'],'line'),iconMode:choice(raw.iconMode,['auto','mono','custom'],'auto'),iconColor:color(raw.iconColor),iconSize:number(raw.iconSize,18,28,22),iconWeight:number(raw.iconWeight,1,3,1.75),bgFavorites:Array.isArray(raw.bgFavorites)?raw.bgFavorites.filter(x=>typeof x==='string').slice(0,30):[],motionStyle:choice(raw.motionStyle,['soft','fluid','fade','slide','elastic','minimal'],'soft'),motionTargets:Object.fromEntries(['pages','buttons','cards','menus','background'].map(k=>[k,raw.motionTargets?.[k]!==false])),motion:raw.motion!==false,intensity:number(raw.intensity,0,100,70),ambientChrome:raw.ambientChrome!==false};
}
export const appearanceKeys9952=['theme','personalTheme','appearanceMode530','ambient5711','ambientScope994','interface315','uiDensity','uiIcon','uiIconColor','uiIconMode','appearance9952','dockStyle363','dock537','navPosition336','sidebarWidth271','sidebarMode','sidebarCollapsed','homeNavTop357','chatStyle5716'];
export function snapshot9952(p){return Object.fromEntries(appearanceKeys9952.filter(k=>Object.hasOwn(p,k)).map(k=>[k,structuredClone(p[k])]));}
export function applySnapshot9952(p,s){for(const k of appearanceKeys9952){if(Object.hasOwn(s,k))p[k]=structuredClone(s[k]);else delete p[k];}return p;}
const alpha=(c,a)=>a>=100?c:a<=0?'transparent':'color-mix(in srgb,'+c+' '+a+'%,transparent)';
export function chromeTokens9952(p,palette,ambient=false){
 const a=prefs9952(p.appearance9952,p),side=a.side,top=a.top,base=side.color==='auto'?palette.chosen:side.color,t=a.sync?base:top.color==='auto'?palette.chosen:top.color;
 const bg=(v,c,kind)=>{let opacity=v.opacity;if(v.style==='glass')opacity=Math.min(opacity,78);if(kind==='top'&&ambient&&a.ambientChrome)opacity=0;return alpha(c,opacity);};
 const surfaceInk=(v,c,kind)=>kind==='top'&&ambient&&a.ambientChrome?palette.ink:readableInk(mix530(palette.bg,c,(v.style==='glass'?Math.min(v.opacity,78):v.opacity)/100));
 const harmonized=a.sync&&top.style==='uniform'&&side.style==='uniform'&&!ambient?{...top,opacity:side.opacity}:top;
 const topInk=surfaceInk(harmonized,t,'top'),sideInk=surfaceInk(side,base,'side');
 const button=palette.dark?'#25262b':'#ffffff';
 return {a,base,t,topBg:bg(harmonized,t,'top'),sideBg:bg(side,base,'side'),topInk,sideInk,button,buttonInk:contrast(t,button)>=4.5?t:readableInk(button),dockBg:bg(a.dock,a.dock.color==='auto'?base:a.dock.color,'dock'),dockInk:surfaceInk(a.dock,a.dock.color==='auto'?base:a.dock.color,'dock')};
}
export function applyVisual9952(root,p,palette,ambient=false){
 const t=chromeTokens9952(p,palette,ambient),a=t.a;
 Object.assign(root.dataset,{k9952Top:a.top.style,k9952Side:a.side.style,k9952Dock:a.dock.style,k9952Icons:a.icons,k58MotionStyle:a.motionStyle,k58IconMode:a.iconMode,...Object.fromEntries(Object.entries(a.motionTargets).map(([k,v])=>['k58Motion'+k[0].toUpperCase()+k.slice(1),String(v)])),k9952Motion:String(a.motion&&a.intensity>0),k9952SideLabels:String(a.side.labels),k9952DockLabels:String(a.dock.labels),k9952Ambient:String(ambient&&a.ambientChrome),k9952Surface:String(a.surfaceEnabled)});
 root.dataset.density=a.density;
 const vars={'--k58-accent-ink':readableInk(palette.chosen),'--k58-icon-size':a.iconSize+'px','--k58-icon-weight':a.iconWeight,'--k58-icon-color':a.iconColor==='auto'?palette.chosen:a.iconColor,'--k52-top-bg':t.topBg,'--k52-side-bg':t.sideBg,'--k52-top-ink':t.topInk,'--k52-side-ink':t.sideInk,'--k52-button-bg':t.button,'--k52-button-ink':t.buttonInk,'--k52-dock-bg':t.dockBg,'--k52-dock-ink':t.dockInk,'--k52-gradient':mix530(t.t,palette.panel,a.top.gradient/100),'--k52-top-base':t.t,'--k52-time':(.08+a.intensity*.0018)+'s','--k534-chrome-bg':t.base,'--k534-chrome-ink':t.sideInk,'--kn-side-bg':t.base,'--kn-side-ink':t.sideInk};
 for(const [key,v] of Object.entries({top:a.top,side:a.side,dock:a.dock})){for(const k of ['height','width','icon','radius','blur','border','shadow','gap'])vars['--k52-'+key+'-'+k]=v[k]+'px';}
 if(p.appearance9952?.side)vars['--k271-sidebar-width']=(a.side.labels?a.side.style==='compact'?Math.min(a.side.width,210):a.side.width:64)+'px';
 for(const k of ['global',...surfaceGroups9952]){
  const v=k==='global'?a.surface:a.overrides[k]||a.surface,c=v.color==='auto'?palette.panel:v.color,op=v.finish==='transparent'?v.opacity/4:v.finish==='glass'?Math.min(v.opacity,80):v.finish==='semi'?Math.min(v.opacity,95):v.opacity;
  const prefix='--k52-'+k+'-';vars[prefix+'bg']=alpha(c,op);vars[prefix+'ink']=readableInk(mix530(palette.bg,c,op/100));vars[prefix+'blur']=(v.style==='glass'||v.finish==='glass'?v.blur:0)+'px';vars[prefix+'radius']=(v.style==='minimal'?Math.min(v.radius,6):v.radius)+'px';vars[prefix+'border']=(v.style==='outline'?Math.max(1,v.border):v.border)+'px';vars[prefix+'line']=v.borderColor==='auto'?palette.line:v.borderColor;vars[prefix+'shadow']=(v.style==='raised'?Math.max(8,v.shadow):v.style==='minimal'||v.style==='outline'?0:v.shadow)+'px';vars[prefix+'gap']=v.gap+'px';
 }
 for(const [k,v] of Object.entries(vars))root.style.setProperty(k,v);
 return a;
}
export function previewPaper9952(n,dark=false){const b=backdrop315(n?.backdrop315),art=appearance(n?.appearance),g=paperGuide(n?.guide),paper=g.paperColor||({cream:'#fcf5e5',dark:'#25262b'}[art.paper])||(dark?'#292b30':'#fffdf9');return {kind:b.kind,css:backdropCss315(b),paper,ink:readableInk(paper),type:art.paper};}
