// Optional Stripe TEST checkout only. Never authorizes production features or real payments.
import {randomUUID} from 'node:crypto';
import {join} from 'node:path';
import {planById,expiry} from './public/billing.js';
const fail=(status,message)=>Object.assign(Error(message),{status});
export const testKey566=k=>typeof k==='string'&&/^sk_test_[A-Za-z0-9_]{12,}$/.test(k);
const sessionId=s=>typeof s==='string'&&/^cs_test_[A-Za-z0-9_]{8,200}$/.test(s);
export function checkout566(order,origin){const p=planById(order.plan);if(!p||p.price<=0||order.cents!==p.price*100)throw fail(400,'Plan inválido.');return new URLSearchParams({mode:'payment','payment_method_types[0]':'card','line_items[0][price_data][currency]':'mxn','line_items[0][price_data][unit_amount]':String(order.cents),'line_items[0][price_data][product_data][name]':`Kundari · ${p.name} (prueba)`,'line_items[0][quantity]':'1',client_reference_id:order.id,success_url:origin+'/',cancel_url:origin+'/', 'adaptive_pricing[enabled]':'false'});}
export function verified566(order,s){return !!(s&&sessionId(s.id)&&s.id===order.session&&s.livemode===false&&s.mode==='payment'&&s.client_reference_id===order.id&&s.currency==='mxn'&&s.amount_total===order.cents&&s.status==='complete'&&s.payment_status==='paid');}
export function createPayments566({root,readJSON,atomic,serial,body,send,key='',fetcher=fetch}){
 const enabled=testKey566(key),file=join(root,'billing-test566.json'),read=async()=>await readJSON(file)||{orders:[]};
 const summary=o=>({id:o.id,plan:o.plan,cents:o.cents,status:o.status,created:o.created,start:o.start??null,end:o.end??null});
 async function stripe(path,params,id){let res;try{res=await fetcher('https://api.stripe.com/v1/checkout/sessions'+path,{method:params?'POST':'GET',headers:{Authorization:'Bearer '+key,...(params?{'Content-Type':'application/x-www-form-urlencoded','Idempotency-Key':id}:{} )},...(params?{body:params}:{}),signal:AbortSignal.timeout(15000),redirect:'error'});}catch{throw fail(502,'No se pudo contactar a Stripe de prueba. Intenta de nuevo.');}if(!res.ok)throw fail(502,'Stripe de prueba rechazó la solicitud. Revisa la configuración.');return res.json();}
 function safeUrl(s){try{const u=new URL(s);if(u.origin==='https://checkout.stripe.com'&&!u.username&&!u.password)return u.href;}catch{}throw fail(502,'Enlace de pago de prueba inválido.');}
 function grant(db,o,t){o.status='test-paid';o.start=Math.max(t,...db.orders.filter(x=>x.user===o.user&&x.status==='test-paid'&&x.id!==o.id).map(x=>x.end));o.end=expiry(planById(o.plan),o.start);}
 return async(req,res,path,u,origin)=>{if(!path.startsWith('/api/account/billing-test/'))return false;const route=path.split('/').at(-1);
 if(route==='mine'&&req.method==='GET'){send(res,200,{enabled,mode:'test',realPayments:false,orders:(await read()).orders.filter(o=>o.user===u.id).map(summary).reverse()});return true;}
 if(req.method!=='POST'||!['create','verify','trial'].includes(route))throw fail(404,'Operación no disponible.');const p=await body(req,4096);
 await serial('billing-test566',async()=>{const db=await read(),t=Date.now();let o;
 if(route==='trial'){if(db.orders.some(x=>x.user===u.id&&x.plan==='trial'))throw fail(409,'La prueba de demostración ya fue utilizada en esta cuenta.');if(db.orders.length>=10000)throw fail(429,'Límite del piloto.');o={id:randomUUID(),user:u.id,plan:'trial',cents:0,created:t,status:'test-paid'};grant(db,o,t);db.orders.push(o);await atomic(file,db);send(res,200,{order:summary(o)});return;}
 if(!enabled)throw fail(503,'Stripe de prueba no configurado. No se realizaron cobros.');
 if(route==='create'){const plan=planById(p?.plan);if(!plan||plan.price<=0)throw fail(400,'Selecciona un plan de pago.');o=db.orders.find(x=>x.user===u.id&&x.plan===plan.id&&x.status==='pending');if(!o){if(db.orders.length>=10000||db.orders.filter(x=>x.user===u.id&&x.created>t-3600000).length>=8)throw fail(429,'Límite de pedidos de prueba.');o={id:randomUUID(),user:u.id,plan:plan.id,cents:plan.price*100,created:t,status:'pending',session:null};db.orders.push(o);await atomic(file,db);}
 const s=o.session?await stripe('/'+encodeURIComponent(o.session)):await stripe('',checkout566(o,origin),o.id);if(!sessionId(s.id)||s.livemode!==false||s.client_reference_id!==o.id||s.amount_total!==o.cents||s.currency!=='mxn'||(o.session&&s.id!==o.session))throw fail(502,'El pedido de prueba no coincide con el proveedor.');o.session=s.id;if(s.status==='expired')o.status='expired';if(verified566(o,s))grant(db,o,t);await atomic(file,db);send(res,200,{order:summary(o),...(o.status==='pending'&&s.status==='open'?{url:safeUrl(s.url)}:{})});return;}
 o=db.orders.find(x=>x.id===p?.id&&x.user===u.id);if(!o)throw fail(404,'Pedido no encontrado.');if(o.status==='pending'&&o.session){const s=await stripe('/'+encodeURIComponent(o.session));if(verified566(o,s))grant(db,o,t);else if(s.id===o.session&&s.livemode===false&&s.status==='expired')o.status='expired';await atomic(file,db);}send(res,200,{order:summary(o)});
 });return true;};
}
