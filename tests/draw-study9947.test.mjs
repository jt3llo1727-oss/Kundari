import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import {inkSettings9947,inkArt9947,INK_COLORS9947,INK_NAMES9947,normalizeInk,packNotebook,notebookPages,widthAt,eraseInk} from '../public/ink-model.js';
import {cleanQuestion,wrongQuestionIds} from '../public/study-model.js';
const app=readFileSync(new URL('../public/app.js',import.meta.url),'utf8');
const ink=readFileSync(new URL('../public/ink-studio.js',import.meta.url),'utf8');
test('instrument settings validate each field and preserve genuine choices',()=>{
 assert.deepEqual(inkSettings9947({tool:'brush',color:'#315fc4',size:90,opacity:40,pressure:false,smoothing:25,snap:true,penOnly:true,erase:'whole'}),{tool:'brush',color:'#315fc4',size:80,opacity:40,pressure:false,smoothing:25,snap:true,penOnly:true,erase:'whole'});
 assert.equal(inkSettings9947({tool:'bogus',color:'bad',opacity:0}).tool,'pen');
 assert.equal(inkSettings9947({tool:'highlighter'}).size,32);
 assert.equal(new Set(INK_COLORS9947).size,12);
 for(const id of Object.keys(INK_NAMES9947))assert.match(inkArt9947(id),/<svg/);
});
test('old and new strokes survive page serialization and pressure behaves distinctly',()=>{
 const old={tool:'marker',color:'#123456',width:20,opacity:.7,pressure:false,points:[{x:20,y:20,p:.5}]};
 const s=[old,{...old,tool:'brush',pressure:true},{...old,tool:'highlighter'}];
 const p=packNotebook([normalizeInk({strokes:s}),normalizeInk({strokes:[old]})],1);
 assert.deepEqual(notebookPages(p)[0].strokes,s);assert.deepEqual(notebookPages(p)[1].strokes,[old]);
 assert.ok(widthAt(s[1],.9)>widthAt(s[1],.1));assert.deepEqual(eraseInk(s,[{x:20,y:20}],10,true),[]);
});
test('actual canvas uses selected settings and retains them across notebook pages',()=>{
 assert.match(ink,/tool=initial.tool,color=initial.color,size=initial.size,opacity=initial.opacity\/100/);
 assert.match(ink,/width:size,opacity,pressure:/);
 assert.match(ink,/initialSettings:settings,onSettings:v=>\{settings=v;\}/);
 assert.match(app,/drawDialog\(settings.tool,settings\)/);
});
test('question creation saves validated resources linked only to the open note',async()=>{
 const source=app.slice(app.indexOf('function studyQuestion9947'),app.indexOf('function guide9947'));
 const n={id:'n1',folder:'f'},state={folders:[{id:'f',name:'Medicina'}],studyData:{questions:[]}};let handler,saves=0;
 const ctx=vm.createContext({note:()=>n,editorPanel9940:()=>({form:(name,html,h)=>{handler=h;return html}}),uid:()=>String(state.studyData.questions.length),state,cleanQuestion,studyData:s=>s.studyData,persist:async()=>{saves++},toast(){}});
 vm.runInContext(source,ctx);
 for(const kind of ['choice','boolean','open','case']){
  ctx.studyQuestion9947(kind);
  await handler(new Map([['prompt','Pregunta'],['context','Caso'],['options','A\nB'],['correct','2'],['answer','Respuesta'],['explanation','Motivo']]));
 }
 assert.equal(saves,4);assert.deepEqual(state.studyData.questions.map(q=>q.kind),['choice','boolean','open','case']);
 assert.ok(state.studyData.questions.every(q=>q.noteId==='n1'&&q.subject==='Medicina'));
 assert.equal(state.studyData.questions[0].answer,'B');
 await assert.rejects(handler(new Map([['prompt',''],['answer','Respuesta']])));
 assert.equal(saves,4);
 assert.deepEqual(wrongQuestionIds([{rows:[{id:'0',correct:false}]},{rows:[{id:'0',correct:true}]}]),[]);
});
test('study panel has distinct create and practice actions without fabricated progress',()=>{
 assert.match(app,/cards=state.cards.filter\(c=>c.noteId===n.id\)/);
 assert.match(app,/questions.filter\(q=>wrong.has\(q.id\)\).length/);
 assert.match(app,/t\('Mapa conceptual','map',\(\)=>openInsert9945\('concept'\)\)/);
 assert.match(app,/t\('Repasar errores','toggle',center\('errors'\)\)/);
});
