import test from 'node:test';
import assert from 'node:assert/strict';
import {prefs9952,applyVisual9952} from '../public/appearance9952.js';
import {palette530} from '../public/appearance530.js';
import {qrSvg9958} from '../public/qr9958.js';
test('appearance 58 persists new motion targets, icon settings and favorite backgrounds',()=>{
 const a=prefs9952({surface:{style:'transparent',opacity:30,finish:'transparent'},icons:'fine',iconMode:'custom',iconColor:'#aabbcc',iconSize:28,iconWeight:2,motionStyle:'elastic',motionTargets:{pages:false},bgFavorites:['mountains']});
 assert.equal(a.surface.style,'transparent');assert.equal(a.icons,'fine');assert.equal(a.motionTargets.pages,false);assert.equal(a.motionTargets.cards,true);assert.deepEqual(a.bgFavorites,['mountains']);
 const root={dataset:{},style:{setProperty(){}}};applyVisual9952(root,{appearance9952:a},palette530('#a65d35','light'));
 assert.equal(root.dataset.k58MotionStyle,'elastic');assert.equal(root.dataset.k58MotionPages,'false');
});
test('local QR generates distinct, valid-shaped vector patterns for invitations and names',()=>{
 const a=qrSvg9958('https://kundari.example/?invitacion=REF-123'),b=qrSvg9958('Kundari · Princesa');
 assert.match(a,/viewBox="0 0 \d+ \d+"/);assert.match(a,/shape-rendering="crispEdges"/);assert.ok(a.length>1000);assert.notEqual(a,b);assert.doesNotMatch(a,/https:\/\//);
});
