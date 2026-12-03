// Exact, bounded local intents; never pretend to understand open-ended chat without a model.
export function localReply9911(text,state={},assistant='Kiremi'){
 const t=String(text).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim().replace(/^[¡¿]+|[!?.,]+$/g,'').trim();
 const name=String(state.profile?.preferredName999||'').trim().slice(0,60),salute=name?', '+name:'';
 if(/^(hola+|holi+|hey|buenos dias|buenas tardes|buenas noches)$/.test(t))return `¡Hola${salute}! Qué gusto verte. ¿Qué te gustaría hacer hoy?`;
 if(/^(gracias|muchas gracias|mil gracias)$/.test(t))return '¡Con gusto! Aquí estoy cuando me necesites.';
 if(/^(adios|hasta luego|nos vemos|bye)$/.test(t))return `¡Hasta pronto${salute}!`;
 if(/^(que pendientes tengo hoy|mis pendientes de hoy|pendientes de hoy)$/.test(t)){
  const d=new Date(),day=[d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');
  const tasks=(Array.isArray(state.tasks)?state.tasks:[]).filter(x=>!x.done&&x.date===day).slice(0,25);
  return tasks.length?'Pendientes con fecha de hoy:\n'+tasks.map(x=>'• '+String(x.title||'Pendiente').slice(0,160)).join('\n'):'No tienes pendientes sin completar con fecha de hoy.';
 }
 return null;
}
