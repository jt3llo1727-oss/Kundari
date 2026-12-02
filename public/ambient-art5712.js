// Original vector wallpapers; local, deterministic and adaptable to the selected palette.
const hex=v=>/^#[0-9a-f]{6}$/i.test(v)?v:'#397779';
const mix=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(parseInt(hex(a).slice(i,i+2),16)*(1-t)+parseInt(hex(b).slice(i,i+2),16)*t).toString(16).padStart(2,'0')).join('');
export const gallery5712=Object.freeze({aurora:'Aurora',lunaria:'Lunaria',laurea:'Laurea',serena:'Serena',eterna:'Eterna',oniria:'Oniria'});
export function artwork5712(kind,p){
 if(!Object.hasOwn(gallery5712,kind))return null;
 const bg=hex(p.bg),accent=hex(p.chosen),dark=p.dark===true;
 const tones={aurora:'#be716e',lunaria:'#354362',laurea:'#989168',serena:'#669e9c',eterna:'#be9875',oniria:'#a997c8'};
 const hue=mix(tones[kind],accent,.30),cream=dark?mix(bg,hue,.18):mix('#fff3df',bg,.42),deep=mix(hue,dark?'#080c1a':'#49383d',.34),gold=mix('#e8bd88',hue,.14);
 const color=t=>mix(cream,hue,t),mount=(d,c,opacity=1)=>`<path d="${d}" fill="${c}" opacity="${opacity}"/>`;
 const branch=(x,y,r,scale,c)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${scale})" fill="${c}"><path d="M0 0 Q-24 -120 18 -290" fill="none" stroke="${c}" stroke-width="3"/>${Array.from({length:10},(_,i)=>{const y=-20-i*25,x=Math.round(-12*Math.sin(i/3));return `<path d="M${x} ${y}q-48 -12 -54 -48q43 7 54 48M${x} ${y-12}q48 -12 55 -48q-45 8 -55 48" opacity="${.55+i*.035}"/>`;}).join('')}</g>`;
 const stars=Array.from({length:85},(_,i)=>`<circle cx="${(i*197+43)%1600}" cy="${(i*83+11)%660}" r="${i%7===0?2.7:1.1}" fill="${gold}" opacity="${.25+(i%6)*.12}"/>`).join('');
 const mountains=()=>[
 mount('M0 506 Q100 447 178 474L330 327 419 391 577 234 662 327 729 284 900 445 1062 301 1175 363 1312 253 1600 434V1000H0Z',color(.34)),
 mount('M0 610 180 424 282 501 420 393 550 524 711 356 815 454 935 404 1110 567 1286 379 1450 538 1600 473V1000H0Z',color(.57)),
 mount('M0 700 Q200 562 377 641T692 614 1020 564 1340 655 1600 549V1000H0Z',color(.76)),
 mount('M0 862 Q260 650 540 817T1090 739 1600 820V1000H0Z',deep)
 ].join('');
 let art='';
 if(kind==='laurea')art=`<rect width="1600" height="1000" fill="url(#paper)"/><rect x="24" y="24" width="1552" height="952" rx="16" stroke="${hue}" stroke-opacity=".22" fill="none" stroke-width="2"/>${branch(70,650,7,1.65,hue)}${branch(1510,980,170,1.6,hue)}${branch(1380,70,194,.9,gold)}<circle cx="800" cy="500" r="278" fill="none" stroke="${gold}" stroke-width="2" opacity=".35"/>`;
 else if(kind==='eterna')art=`<circle cx="1190" cy="265" r="122" fill="${gold}" opacity=".7"/>${mountains()}<g fill="${color(.22)}" stroke="${color(.48)}" stroke-width="3">${[0,1,2,3].map(i=>`<path d="M${i*400-55} 1000V420a150 150 0 0 1 300 0V1000h-36V420a114 114 0 0 0-228 0V1000Z"/>`).join('')}</g><path d="M0 900H1600V1000H0Z" fill="${color(.27)}"/><path d="M0 933H1600M0 973H1600" stroke="${color(.5)}" stroke-width="2"/>`;
 else if(kind==='lunaria')art=`<rect width="1600" height="1000" fill="url(#night)"/>${stars}<circle cx="1250" cy="215" r="107" fill="${gold}"/><circle cx="1285" cy="185" r="99" fill="${deep}"/>${mountains()}${branch(80,990,12,.95,deep)}`;
 else if(kind==='serena')art=`<circle cx="1210" cy="195" r="100" fill="${gold}" opacity=".55"/>${mountains()}<path d="M0 760Q400 711 800 760T1600 720V1000H0Z" fill="url(#lake)"/>${Array.from({length:21},(_,i)=>`<path d="M${(i*157)%1450} ${790+i*9}h${40+(i*67)%240}" stroke="${cream}" stroke-width="${i%3+1}" stroke-opacity=".28" stroke-linecap="round"/>`).join('')}${branch(48,1000,4,1.1,deep)}`;
 else if(kind==='oniria')art=`<circle cx="1230" cy="165" r="120" fill="${gold}" opacity=".62"/><g fill="${cream}" opacity=".48">${[0,1,2,3,4].map(i=>`<ellipse cx="${100+i*330}" cy="${270+(i%2)*85}" rx="215" ry="52"/>`).join('')}</g>${mountains()}${branch(1530,950,178,1.3,hue)}`;
 else art=`<circle cx="1220" cy="210" r="112" fill="${gold}" opacity=".88"/>${mountains()}${branch(70,990,-12,1.45,deep)}${branch(1530,995,13,1.12,deep)}`;
 const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1000" viewBox="0 0 1600 1000"><defs><linearGradient id="sky" x2=".2" y2="1"><stop stop-color="${cream}"/><stop offset="1" stop-color="${color(.65)}"/></linearGradient><linearGradient id="night" x2="0" y2="1"><stop stop-color="${deep}"/><stop offset="1" stop-color="${hue}"/></linearGradient><linearGradient id="lake" x2="0" y2="1"><stop stop-color="${color(.52)}"/><stop offset="1" stop-color="${deep}"/></linearGradient><pattern id="paper" width="17" height="19" patternUnits="userSpaceOnUse"><circle cx="2" cy="4" r=".8" fill="${hue}" opacity=".13"/><path d="M9 15l3 -2" stroke="${hue}" stroke-opacity=".11"/></pattern></defs><rect width="1600" height="1000" fill="url(#sky)"/>${art}</svg>`;
 return 'data:image/svg+xml,'+encodeURIComponent(svg);
}
