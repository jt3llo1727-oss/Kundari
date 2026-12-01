// Local demonstration only. Never use local state to authorize paid features.
export const plans=Object.freeze([
  {id:'trial',name:'Prueba gratuita',price:0,days:3,period:'3 días'},
  {id:'day',name:'Pase diario',price:29,days:1,period:'1 día'},
  {id:'week',name:'Semanal',price:69,days:7,period:'7 días'},
  {id:'fortnight',name:'Quincenal',price:99,days:15,period:'15 días'},
  {id:'month',name:'Mensual',price:149,months:1,period:'1 mes'},
  {id:'quarter',name:'Trimestral',price:399,months:3,period:'3 meses'},
  {id:'semester',name:'Semestral',price:699,months:6,period:'6 meses'},
  {id:'year',name:'Anual',price:1199,months:12,period:'12 meses'}
].map(Object.freeze));
export const methods=Object.freeze({card:'Tarjeta de crédito o débito',spei:'Transferencia SPEI',cash:'Efectivo en tiendas (p. ej. OXXO)',wallet:'Cartera digital'});
export const planById=id=>plans.find(p=>p.id===id);
export function expiry(plan,now){if(plan.days)return now+plan.days*86400000;const date=new Date(now),day=date.getUTCDate();date.setUTCDate(1);date.setUTCMonth(date.getUTCMonth()+plan.months);const last=new Date(date);last.setUTCMonth(last.getUTCMonth()+1,0);date.setUTCDate(Math.min(day,last.getUTCDate()));return date.getTime();}
export function billingState(raw){const history=Array.isArray(raw?.history)?raw.history.filter(r=>planById(r?.plan)&&Number.isFinite(r.start)&&Number.isFinite(r.end)&&r.end>r.start&&typeof r.cancelled==='boolean'&&(r.method===null||Object.hasOwn(methods,r.method))).slice(-30).map(r=>({...r})):[];return {history,trialUsed:raw?.trialUsed===true||history.some(r=>r.plan==='trial')};}
export function activeDemo(raw,now=Date.now()){return billingState(raw).history.findLast(r=>!r.cancelled&&r.start<=now&&r.end>now)||null;}
export function startDemo(raw,id,method,now=Date.now()){const s=billingState(raw),p=planById(id);if(!p)throw Error('Plan no válido.');if(activeDemo(s,now))throw Error('Termina la simulación actual antes de iniciar otra.');if(id==='trial'&&s.trialUsed)throw Error('La prueba de demostración ya se utilizó en este perfil local.');if(id!=='trial'&&!Object.hasOwn(methods,method))throw Error('Selecciona un método de pago de ejemplo.');s.history.push({plan:id,method:id==='trial'?null:method,start:now,end:expiry(p,now),cancelled:false});s.history=s.history.slice(-30);s.trialUsed ||= id==='trial';return s;}
export function cancelDemo(raw,now=Date.now()){const s=billingState(raw);const r=s.history.findLast(r=>!r.cancelled&&r.start<=now&&r.end>now);if(r)r.cancelled=true;return s;}
export const mxn=amount=>new Intl.NumberFormat('es-MX',{style:'currency',currency:'MXN',maximumFractionDigits:0,minimumFractionDigits:0}).format(amount);
