import test from 'node:test';
import assert from 'node:assert/strict';
import {dueNotices} from '../public/workspace27.js';
const make=(tasks=[],items=[])=>({folders:[],notes:[],tasks,routines27:{items,done:{}},academic:{classes:[],terms:[],grades:[]}});
const day='2026-12-03',next='2026-12-04';
const task=(id,reminder9930,date=day,time='12:00')=>({id,title:id,date,time,reminder9930,done:false});
test('per-activity reminders honor lead, disabled and completed tasks',()=>{const state=make([task('now','0'),task('advance','30'),task('off','none'),{...task('done','30'),done:true}]);assert.deepEqual(dueNotices(state,new Date(2026,11,3,11,40)).map(x=>x.title),['advance']);assert.deepEqual(dueNotices(state,new Date(2026,11,3,12,0)).map(x=>x.title),['now','advance']);});
test('reminders can cross midnight and retain date-based identity',()=>{const state=make([task('tomorrow','1440',next,'09:00'),task('midnight','15',next,'00:05')]);assert.deepEqual(dueNotices(state,new Date(2026,11,3,8,59)),[]);assert.deepEqual(dueNotices(state,new Date(2026,11,3,9,0)).map(x=>x.id),[next+':tasks:tomorrow']);assert.equal(dueNotices(state,new Date(2026,11,3,23,55)).length,2);});
test('routine reminder respects weekdays and pause',()=>{const state=make([],[{id:'r',title:'R',days:[3],time:'12:00',reminder9930:'30'},{id:'p',title:'P',days:[3],time:'12:00',paused:true}]);assert.deepEqual(dueNotices(state,new Date(2026,11,3,11,40)).map(x=>x.title),['R']);});
