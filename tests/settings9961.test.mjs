import test from 'node:test';
import assert from 'node:assert/strict';
import {createSupport9961} from '../support9961.mjs';
import {prefs9912,apply9912} from '../public/accessibility9912.js';
test('Support requests are private, authenticated founder inbox and replies are real',async()=>{
 let db=null;
 const api=createSupport9961({root:'/tmp',readJSON:async()=>structuredClone(db),atomic:async(_,v)=>{db=structuredClone(v)},serial:async(_,f)=>f(),body:async req=>req.data,send:(res,status,data)=>Object.assign(res,{status,data}),founderEligible:u=>u.id==='founder'});
 const a={id:'a'},b={id:'b'},founder={id:'founder'};
 async function req(route,user,data){const res={};await api({method:data?'POST':'GET',data},res,'/api/account/support9961/'+route,user);return res.data;}
 const made=await req('create',a,{category:'problem',subject:'Prueba',message:'Hola'});assert.equal(made.tickets.length,1);assert.equal(made.tickets[0].owner,undefined);
 const id=made.tickets[0].id;assert.equal((await req('mine',b)).tickets.length,0);
 await assert.rejects(req('inbox',b),{status:403});await assert.rejects(req('reply',b,{id,message:'intrusión'}),{status:404});
 assert.equal((await req('inbox',founder)).tickets[0].id,id);
 await req('reply-admin',founder,{id,message:'Respuesta',resolve:true});
 const read=await req('mine',a);assert.equal(read.tickets[0].status,'resolved');assert.equal(read.tickets[0].messages[1].message,'Respuesta');
 await req('reply',a,{id,message:'Gracias'});assert.equal((await req('mine',a)).tickets[0].status,'open');
 await assert.rejects(req('create',a,{category:'problem',subject:'mal',message:'x',attachment:'data:text/html;base64,WA=='}),{status:400});
});
test('Accessibility visual and motor preferences are persistent and applied as attributes',()=>{
 const p=prefs9912({contrast:true,opaque:true,targets:true,focus:true,homeMode:'simple'}), set=new Set();
 apply9912({toggleAttribute(k,v){if(v)set.add(k);else set.delete(k);}},p);
 for(const key of ['contrast','opaque','targets','focus'])assert.ok(set.has('data-cog-'+key));
 assert.equal(p.homeMode,'simple');assert.equal(prefs9912({focus:'true'}).focus,false);
});
