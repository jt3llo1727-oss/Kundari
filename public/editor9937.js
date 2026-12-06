// Pure helpers shared by the editor controls and tests. No network or data migration.
export function visibleTools9937(keys,tools){
 const valid=new Map(tools.map(t=>[t[0]+(t[1]?':'+t[1]:''),t]));
 return [...new Set(Array.isArray(keys)?keys:[])].filter(k=>valid.has(k)).slice(0,12).map(k=>valid.get(k));
}
export function countTools9937(buttons,query,matches){
 let count=0;
 for(const b of buttons){const visible=matches([b.textContent,b.title,b.getAttribute('aria-label')].join(' '),query);b.classList.toggle('k9936-filtered',!visible);if(visible)count++;}
 return count;
}
