// A browser-local namespace, not encryption or an authorization boundary.
export function accountScope569(account){const email=typeof account?.email==='string'?account.email.trim().toLowerCase():'';return email?'account:'+encodeURIComponent(email):'local';}
let scope='local';
export function setScope569(value){scope=value;}
export function currentScope569(){return scope;}
export function databaseName569(value=scope){return value==='local'?'kundari-local-v1':'kundari-local-v1:'+value;}
export function scopedStorage569(storage=globalThis.localStorage,value=scope){const key=k=>value==='local'?k:'kundari.scope569.'+value+'.'+k;return {getItem:k=>storage.getItem(key(k)),setItem:(k,v)=>storage.setItem(key(k),v),removeItem:k=>storage.removeItem(key(k))};}
export const SESSION_CHANGE569='kundari.session-change569';
export function notifySession569(storage=globalThis.localStorage){try{storage.setItem(SESSION_CHANGE569,String(Date.now())+'-'+Math.random());}catch{}}
