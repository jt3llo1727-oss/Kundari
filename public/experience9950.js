// Local experience helpers. No external requests and no modification of saved resources.
export const noticeCategories9950=Object.freeze([['tasks','Pendientes'],['routines','Rutinas'],['agenda','Agenda'],['membership','Cuenta'],['versions','Novedades']]);
export function visibleNotices9950(items,read=[],dismissed=[],filter='all'){
 const seen=new Set(read),hidden=new Set(dismissed);
 return items.filter(n=>filter==='dismissed'?hidden.has(n.id):!hidden.has(n.id)&&(filter==='all'||filter==='unread'&&!seen.has(n.id)||filter==='important'&&['tasks','agenda','routines','membership'].includes(n.category)||filter===n.category));
}
export function dismissNotice9950(ids,id,restore=false){const set=new Set(Array.isArray(ids)?ids:[]);if(restore)set.delete(id);else if(typeof id==='string'&&id)set.add(id);return [...set].slice(-1000);}
export function capacityText9950(capacity){if(capacity?.remaining&&Number.isFinite(capacity.remaining.quick)&&Number.isFinite(capacity.remaining.advanced))return `Capacidad mensual disponible: ${capacity.remaining.quick} rápidas y ${capacity.remaining.advanced} avanzadas. Sujeta a límites de seguridad y presupuesto del servidor.`;return 'La capacidad depende del piloto habilitado en tu cuenta. Consulta la conexión para conocer su disponibilidad.';}
export function studyMatches9950(value,query){const norm=v=>String(v??'').normalize('NFD').replace(/\p{M}/gu,'').toLocaleLowerCase('es');return norm(query).trim().split(/\s+/).every(term=>norm(value).includes(term));}
export function deckSummary9950(cards,now=Date.now()){const groups=new Map();for(const c of cards){const key=c.subject||'';const g=groups.get(key)||{subject:key,total:0,due:0,reviewed:0};g.total++;if(!c.due||Number(c.due)<=now)g.due++;if(Number(c.reviews)>0)g.reviewed++;groups.set(key,g);}return [...groups.values()].sort((a,b)=>a.subject.localeCompare(b.subject,'es'));}
