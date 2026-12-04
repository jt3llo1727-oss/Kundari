// Local learning analytics. Reading or opening an item never implies mastery.
const list=x=>Array.isArray(x)?x:[];
const subject=x=>String(x?.subject||'');
const match=(x,name)=>!name||subject(x)===name;
export function learningSummary9963(state,now=Date.now()){
 const s=state.studyData||{},cards=list(state.cards),qs=list(s.questions),reviews=list(s.reviews),attempts=list(s.attempts),groups=new Map();
 const row=name=>{if(!groups.has(name))groups.set(name,{subject:name,cards:0,reviewed:0,due:0,questions:0,practiced:0,evaluated:0,correct:0,errors:0});return groups.get(name);};
 const reviewed=new Set(reviews.filter(r=>Number.isFinite(r.at)&&r.at<=now).map(r=>r.id));
 const latest=new Map();for(const a of attempts.slice().sort((a,b)=>(Number(a.at)||0)-(Number(b.at)||0)))for(const r of list(a.rows))if(r.id)latest.set(r.id,r);
 for(const c of cards){const r=row(subject(c));r.cards++;if(reviewed.has(c.id)||Number(c.reviews)>0)r.reviewed++;if(!c.due||c.due<=now)r.due++;}
 for(const q of qs){const r=row(subject(q));r.questions++;const last=latest.get(q.id);if(!last)continue;if(last.answered===true||last.correct===true)r.practiced++;if(last.pending!==true&&(last.answered===true||last.correct===true)){r.evaluated++;if(last.correct===true)r.correct++;else r.errors++;}}
 return [...groups.values()].sort((a,b)=>a.subject.localeCompare(b.subject,'es'));
}
export function reviewSelection9963(state,{name='',minutes=10}={},now=Date.now()){
 const budget=Number(minutes);if(!Number.isInteger(budget)||budget<1||budget>180)throw Error('Elige entre 1 y 180 minutos.');
 const s=state.studyData||{},latest=new Map();for(const a of list(s.attempts).slice().sort((a,b)=>(Number(a.at)||0)-(Number(b.at)||0)))for(const r of list(a.rows))if(r.id)latest.set(r.id,r);
 const cards=list(state.cards).filter(c=>match(c,name)&&(!c.due||c.due<=now)).sort((a,b)=>(Number(b.lapses)||0)-(Number(a.lapses)||0)||(Number(a.due)||0)-(Number(b.due)||0));
 const errors=list(s.questions).filter(q=>match(q,name)&&latest.get(q.id)?.answered===true&&latest.get(q.id)?.correct===false&&latest.get(q.id)?.pending!==true);
 // Alternate questions and cards when both exist; estimates, never a compulsory timer.
 const chosen={cards:[],questions:[],minutes:budget,estimated:0};let i=0,j=0;
 while(i<cards.length||j<errors.length){let changed=false;if(j<errors.length&&chosen.estimated+2<=budget){chosen.questions.push(errors[j++].id);chosen.estimated+=2;changed=true;}if(i<cards.length&&chosen.estimated+1<=budget){chosen.cards.push(cards[i++].id);chosen.estimated++;changed=true;}if(!changed)break;}
 return chosen;
}
export function dateKey9963(d){return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;}
function parseDate(value){if(!/^\d{4}-\d{2}-\d{2}$/.test(value))return null;const d=new Date(value+'T12:00:00');return Number.isFinite(+d)&&dateKey9963(d)===value?d:null;}
export function examPlan9963(state,raw,now=Date.now()){
 const name=String(raw.name||'').trim().slice(0,150),subjectName=String(raw.subject||'').slice(0,120),date=String(raw.date||''),end=parseDate(date),today=parseDate(dateKey9963(new Date(now))),minutes=Number(raw.minutes);
 if(!name||!end||end<today||!Number.isInteger(minutes)||minutes<5||minutes>240)throw Error('Completa nombre, fecha vigente y minutos libres (5–240).');
 const days=[];for(let d=new Date(today);d<=end&&days.length<90;d.setDate(d.getDate()+1))days.push(dateKey9963(d));if(days.at(-1)!==date)throw Error('Elige una fecha dentro de los próximos 90 días.');
 const topic=String(raw.topic||'').trim().slice(0,2000),notes=list(state.notes),files=list(state.files),noteId=notes.some(n=>n.id===raw.noteId)?raw.noteId:'',fileId=files.some(n=>n.id===raw.fileId)?raw.fileId:'';
 const cards=list(state.cards).filter(c=>match(c,subjectName)),questions=list(state.studyData?.questions).filter(q=>match(q,subjectName));
 const rows=days.map((day,i)=>{const final=i===days.length-1,steps=[];let left=Math.max(5,Math.floor(minutes*.75));const add=(kind,label,cap)=>{const n=Math.min(left,cap);if(n>=1){steps.push({kind,label,minutes:n,done:false});left-=n;}};if(minutes>=20)add('break','Descanso breve',5);if(final||i%2===1){if(questions.length)add('questions','Practicar preguntas del banco',Math.ceil(minutes*.5));if(cards.length)add('cards','Repasar flashcards',Math.ceil(minutes*.35));}else{if(noteId||fileId||topic)add('reading','Revisar temario y fuentes elegidas',Math.ceil(minutes*.5));if(cards.length)add('cards','Repasar flashcards',Math.ceil(minutes*.35));if(questions.length)add('questions','Practicar preguntas del banco',Math.ceil(minutes*.35));}if(left>0)add('manual',final?'Repaso final / autoevaluación':'Revisar conceptos y preparar recursos',left);return {day,steps};});
 return {name,subject:subjectName,date,minutes,topic,noteId,fileId,rows};
}
export function savePlan9963(s,plan,id){if(!plan?.rows?.length||!id)return false;const plans=list(s.plans9963);if(plans.length>=30)throw Error('Hay 30 planes guardados. Retira uno antes de crear otro.');s.plans9963=[...plans,{...structuredClone(plan),id}];return true;}
export function moveStep9963(plan,day,index,target){const from=plan?.rows?.find(r=>r.day===day),to=plan?.rows?.find(r=>r.day===target),step=from?.steps?.[index];if(!step||step.done||!to||from===to||to.steps.reduce((n,x)=>n+x.minutes,0)+step.minutes>plan.minutes)return false;from.steps.splice(index,1);to.steps.push(step);return true;}
