import {CORE_URL340} from './public/kairumi-connect340.js';
// Fixed loopback destination, no redirects, no credentials or user-provided URLs.
export async function probeCore340(fetcher=globalThis.fetch){try{const r=await fetcher(CORE_URL340,{method:'GET',redirect:'error',signal:AbortSignal.timeout(2500),headers:{Accept:'text/html'}});const reachable=r.ok===true;await r.body?.cancel().catch(()=>{});return {reachable,identityVerified:false};}catch{return {reachable:false,identityVerified:false};}}
