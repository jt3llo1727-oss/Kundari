// Read-only UI helpers. Never authorize paid features or change balance.
export function tourIndex800(preferences,page,length){const n=preferences?.progress?.[page];return Number.isInteger(n)&&n>=0&&n<length?n:0;}
export function membershipSummary800(orders,now=Date.now()){
 const verified=(Array.isArray(orders)?orders:[]).filter(o=>o?.status==='test-paid'&&Number.isFinite(o.start)&&Number.isFinite(o.end)&&o.end>o.start);
 const active=verified.filter(o=>o.start<=now&&o.end>now).sort((a,b)=>b.end-a.end)[0]||null;
 return {active,upcoming:verified.filter(o=>o.start>now).sort((a,b)=>a.start-b.start),pending:(Array.isArray(orders)?orders:[]).filter(o=>o?.status==='pending').length,realPayments:false,charged:0};
}
