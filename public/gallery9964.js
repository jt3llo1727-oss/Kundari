// Portable appearance only. No documents, IDs, user names, images, links, or private data.
const choices={
 pattern:'composition plain grid dots diagonal classic linen leather paper gradient botanical geometric vichy stripe terrazzo waves checker polka deco stars abstract hearts organic kraft cahier moons flowers diamonds laurels lace butterflies crosses vintage',
 shape:'portfolio folder classic studio archive binder envelope tab book notebook deluxe simple rounded',
 finish:'original mate linen paper satin smooth glass softtouch leather velvet marble',
 binding:'spine spiral stitched rings discs hardback flexible',labelStyle:'classic minimal foil rounded oval band',
 font:'serif sans mono',align:'left center right',closure:'clasp button ribbon elastic buckle none',
 sheetForm:'single stack fold holes tabs',sheetColor:'auto custom',sheetMaterial:'plain paper linen matte',sheetPattern:'none lined grid dots stars',sheetDecor:'none star leaf heart sun',style:'document fill immersive minimal editorial classic compact',size:'short medium tall'
};
const colors=new Set('color spine label symbolInk titleInk patternInk clasp paperColor borderColor'.split(' '));
const nums={spineWidth:[3,18],titleSize:[12,40],patternScale:[50,200],patternOpacity:[0,100],patternRotation:[-180,180]};
export function cleanDesign64(raw){const out={};if(!raw||typeof raw!=='object')return out;for(const [k,v] of Object.entries(raw)){if(colors.has(k)&&typeof v==='string'&&/^#[0-9a-f]{6}$/i.test(v))out[k]=v.toLowerCase();else if(Object.hasOwn(choices,k)&&choices[k].split(' ').includes(v))out[k]=v;else if(Object.hasOwn(nums,k)&&(typeof v==='number'||typeof v==='string'&&v!=='')&&Number.isFinite(Number(v)))out[k]=Math.min(nums[k][1],Math.max(nums[k][0],Number(v)));else if(['hideLabel','stitch','date','preview'].includes(k))out[k]=v===true||v==='on';}return out;}
export function galleryInput64(raw){const kind=raw?.kind,title=typeof raw?.title==='string'?raw.title.trim().slice(0,60):'',style=cleanDesign64(raw?.style);if(!['folder','book','note'].includes(kind)||!title||!Object.keys(style).length)return null;return {kind,title,style};}
export const officialDesigns64=[
 {id:'official-folder64',kind:'folder',title:'Portafolio',style:{shape:'portfolio',pattern:'plain',finish:'mate',closure:'clasp'}},
 {id:'official-book64',kind:'book',title:'Composition',style:{pattern:'composition',binding:'spine',finish:'original',labelStyle:'classic'}},
 {id:'official-note64',kind:'note',title:'Editorial',style:{style:'document',sheetForm:'single',sheetColor:'auto',sheetMaterial:'paper',font:'serif'}}
];
