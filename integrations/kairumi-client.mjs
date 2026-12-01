// Server-only client. Never import into frontend code or expose the key to browsers.
export function createEcosystemClient({app,key,port=4173,fetcher=globalThis.fetch}={}){
 if(!['kundari','kaedari','kynari','kiyari'].includes(app)||typeof key!=='string'||!/^[A-Za-z0-9_-]{32,128}$/.test(key)||!Number.isInteger(port)||port<1||port>65535)throw Error('Configuración de integración inválida.');
 return async function chat({messages,tone='adaptable',processingProfile='balanced'}={}){
  const r=await fetcher(`http://127.0.0.1:${port}/api/kairumi/ecosystem/v1/chat`,{method:'POST',redirect:'error',headers:{Authorization:`Bearer ${key}`,'Content-Type':'application/json'},body:JSON.stringify({app,messages,tone,processingProfile}),signal:AbortSignal.timeout(185000)});
  if(!r.ok)throw Error(`Kairumi no disponible (${r.status}).`);return r.json();
 };
}
