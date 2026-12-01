// Local companion recommendations; no network, no memory writes or automatic actions.
import {localDay,validDay} from './academic-model.js';
const array=x=>Array.isArray(x)?x:[];
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
export function companion553(state={},now=new Date()){
 const today=localDay(now),end=new Date(now);end.setDate(end.getDate()+7);const until=localDay(end);
 const tasks=array(state.tasks).filter(t=>t&&!t.done&&validDay(t.date)&&['task','exam','study',undefined,''].includes(t.kind));
 const due=tasks.filter(t=>t.date<=today).length,exams=tasks.filter(t=>t.kind==='exam'&&t.date>=today&&t.date<=until).length;
 const cards=array(state.cards).filter(c=>c&&(!c.due||Number(c.due)<=now.getTime())).length;
 const choices=[];if(due||exams)choices.push({id:'plan',title:'Organizar mi estudio',detail:`${due} pendientes para hoy o antes · ${exams} exámenes próximos`});
 if(cards)choices.push({id:'review',title:'Repasar tarjetas',detail:`${cards} tarjetas disponibles para repasar`});
 choices.push({id:'focus',title:'Una sesión de concentración',detail:'Elige tu duración y empieza cuando quieras.'});
 choices.push({id:'help',title:'Aprender a usar Kundari',detail:'Consulta la guía oficial de la aplicación.'});
 return {due,exams,cards,choices};
}
export function connection553({httpStatus,configured,reachable,installed,failed=false}={}){
 if(httpStatus===403)return 'Vista móvil local: el chat de IA no está disponible por esta conexión. En la Mac, abre http://127.0.0.1:4173/.';
 if(failed||httpStatus>=400)return 'No se pudo conectar al servidor de Kundari. Comprueba que la Terminal siga ejecutando la aplicación.';
 if(!configured)return 'Motor sin configurar. En la Mac, abre Ollama y reinicia Kundari con npm run start:ia:cel. El comando prepara el modelo y comprueba una respuesta.';
 if(reachable===false)return 'Modelo configurado, pero Ollama no responde. Abre Ollama y vuelve a comprobar el motor.';
 if(installed===false)return 'Ollama responde, pero falta descargar el modelo configurado.';
 if(reachable&&installed)return 'Ollama responde y el modelo está instalado. Envía un mensaje para probar la generación.';
 return 'Modelo configurado. Comprueba el motor antes de conversar.';
}
export function mountCompanion553(root,ctx,name){
 const render=()=>{root.innerHTML=`<section class="k553-companion"><div class="eyebrow">TU COMPAÑERO DE ESTUDIO</div><h2>Un momento con ${esc(name)}</h2><p>¿Qué te gustaría hacer ahora? Puedes revisar tus pendientes y elegir una actividad. Todo se calcula en este dispositivo.</p><button class="primary" type="button" data-k553-review>Ver sugerencias de mi espacio</button><div data-k553-result aria-live="polite"></div><button type="button" data-kp="tab" data-id="chat">Volver al chat</button></section>`;root.querySelector('[data-k553-review]').onclick=()=>{const data=companion553(ctx.state);root.querySelector('[data-k553-result]').innerHTML=`<div class="k553-choices">${data.choices.map(c=>`<button type="button" data-k553-action="${c.id}"><strong>${esc(c.title)}</strong><small>${esc(c.detail)}</small></button>`).join('')}</div><p class="muted">Sugerencias locales, no respuestas generadas por IA. No se cambia tu agenda ni se inicia una sesión automáticamente.</p>`;root.querySelectorAll('[data-k553-action]').forEach(b=>b.onclick=()=>{const id=b.dataset.k553Action;if(id==='plan'||id==='help'){const t=root.closest('#k216-chat-root')?.querySelector(`[data-kp="tab"][data-id="${id==='plan'?'planner552':'help546'}"]`);if(t)t.click();else{const proxy=document.createElement('button');proxy.dataset.kp='tab';proxy.dataset.id=id==='plan'?'planner552':'help546';root.append(proxy);proxy.click();proxy.remove();}}else ctx.go?.(id==='review'?'study':'focus');});};};render();
}
