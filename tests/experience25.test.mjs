import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {cleanChat,chatPrompt,cleanPersonal} from '../public/kairumi-core.js';
const read=f=>readFile(new URL('../public/'+f,import.meta.url),'utf8');
test('companion identity uses chosen name as bounded data',()=>{const r=cleanChat({app:'kundari',messages:[{role:'user',content:'Hola'}],companion:true,companionName:'Nube'});assert.equal(r.companionName,'Nube');assert.match(chatPrompt(r)[0].content,/Nube/);assert.equal(cleanChat({...r,companion:false}).companionName,'');});
test('existing personal chats survive cleaning with both legacy flags',()=>{const messages=[{role:'user',content:'Hola'},{role:'assistant',content:'Hola'}];const c=cleanPersonal({version:1,settings:{memory:'off',tone:'adaptable'},chats:[{id:'a',title:'Antes',messages,companion:true},{id:'b',title:'Otra',messages,companion:false}],memories:[]});assert.equal(c.chats.length,2);assert.deepEqual(c.chats[0].messages,messages);});
test('one chat entry and approved mark cached',async()=>{const s=await read('kairumi-personal.js');assert.doesNotMatch(s,/data-kp="companion"|kpi-orb">✦/);assert.match(s,/companion:hasPet\(\)/);assert.match(await read('sw.js'),/kundari-0\.57.*assets\/kairumi-cerbero.svg/);assert.match(await read('assets/kairumi-cerbero.svg'),/fill-rule="evenodd"/);});
