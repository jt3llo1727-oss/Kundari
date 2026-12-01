// Local recommendations based on actual study records, not a prediction of mastery.
import {localDay,wrongQuestionIds} from './study-model.js';
export function studyPlan(state,now=Date.now()){
 const s=state.studyData||{},cards=Array.isArray(state.cards)?state.cards:[],questions=Array.isArray(s.questions)?s.questions:[],reviews=Array.isArray(s.reviews)?s.reviews:[],attempts=Array.isArray(s.attempts)?s.attempts:[];
 const rows=new Map(),row=name=>{const key=String(name||'');if(!rows.has(key))rows.set(key,{subject:key,due:0,newCards:0,errors:0,cards:0,questions:0});return rows.get(key);};
 const wrong=new Set(wrongQuestionIds(attempts));
 for(const c of cards){const r=row(c.subject);r.cards++;if(!c.due||c.due<=now){r.due++;if(!c.reviews)r.newCards++;}}
 for(const q of questions){const r=row(q.subject);r.questions++;if(wrong.has(q.id))r.errors++;}
 const day=localDay(now),today=reviews.reduce((n,r)=>n+(localDay(r.at)===day?1:0),0),goal=Math.max(1,Math.min(500,Math.round(Number(s.goal)||20)));
 return {today,goal,remaining:Math.max(0,goal-today),subjects:[...rows.values()].filter(r=>r.due||r.errors).sort((a,b)=>(b.errors*2+b.due)-(a.errors*2+a.due)||a.subject.localeCompare(b.subject,'es')),totalDue:[...rows.values()].reduce((n,r)=>n+r.due,0),totalErrors:[...rows.values()].reduce((n,r)=>n+r.errors,0)};
}
export function privateProgress(state,now=Date.now()){
 const p=studyPlan(state,now),s=state.studyData||{},attempts=Array.isArray(s.attempts)?s.attempts:[];
 const evaluated=attempts.reduce((n,a)=>n+Math.max(0,Number(a.total)||0),0),correct=attempts.reduce((n,a)=>n+Math.max(0,Number(a.correct)||0),0);
 return {schema:'kundari-study-summary-v1',day:localDay(now),reviewsToday:p.today,dailyGoal:p.goal,dueCards:p.totalDue,pendingErrors:p.totalErrors,exams:attempts.length,evaluated,correct};
}
