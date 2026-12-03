import test from 'node:test';
import assert from 'node:assert/strict';
import {checkout995} from '../public/finance950.js';
import {links990} from '../public/economy990.js';
test('checkout creates real order before returning an allowlisted URL',async()=>{const calls=[];const request=async(...a)=>{calls.push(a);return a[0].endsWith('/orders')?{mode:'mp-review',orders:[]}:{mode:'mp-review',orders:[{test:false,status:'pending',provider:'mercadopago',product:'year',checkoutUrl:links990.year}]};};assert.equal(await checkout995(request,'year'),links990.year);assert.deepEqual(calls,[['finance950/orders'],['finance950/order','POST',{product:'year'}]]);});
test('checkout never charges in simulation or founder account or with pending order',async()=>{for(const d of [{mode:'simulation',orders:[]},{mode:'mp-review',orders:[],access:{role:'founder'}},{mode:'mp-review',orders:[{test:false,status:'pending'}]}]){let calls=0;await assert.rejects(checkout995(async()=>{calls++;return d;},'year'));assert.equal(calls,1);}});
test('checkout rejects untrusted redirects',async()=>{await assert.rejects(checkout995(async path=>path.endsWith('/orders')?{mode:'mp-review',orders:[]}:{mode:'mp-review',orders:[{test:false,status:'pending',provider:'mercadopago',product:'year',checkoutUrl:'https://example.com'}]},'year'));});
