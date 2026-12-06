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

// Search sessions temporarily reveal matching groups without changing their normal collapsed state.
export function filterGroups9937(root,query,matches,opened){
 const active=String(query||'').trim().length>0;
 let count=0;
 const buttons=[...root.querySelectorAll('button')].filter(b=>!b.closest('[hidden]'));
 const groups=[...root.querySelectorAll('details,.k9933-advanced-group,.k9934-layout,.k9933-category-row')].filter(g=>!g.closest('[hidden]'));
 if(active){
  for(const group of groups){if(group.tagName==='DETAILS'&&!opened.has(group))opened.set(group,group.open);}
 }else{
  for(const [group,open] of opened)group.open=open;
  opened.clear();
 }
 for(const b of buttons){
  const group=b.closest('details,.k9933-advanced-group,.k9934-layout');
  const heading=group?.querySelector('summary,strong,span')?.textContent||'';
  const visible=!active||matches([b.textContent,b.title,b.getAttribute('aria-label'),heading].join(' '),query);
  b.classList.toggle('k9936-filtered',!visible);
  if(visible)count++;
 }
 for(const group of groups){
  const visible=[...group.querySelectorAll('button')].some(b=>buttons.includes(b)&&!b.classList.contains('k9936-filtered'));
  group.classList.toggle('k9936-filtered',active&&!visible);
  if(active&&visible&&group.tagName==='DETAILS')group.open=true;
 }
 return count;
}
