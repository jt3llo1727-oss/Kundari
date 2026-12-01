// Bounded, server-enforced inference presets. These affect real Ollama requests.
export const engineProfiles545=Object.freeze({
 balanced:Object.freeze({label:'Equilibrado',description:'Uso general',num_predict:2048,num_ctx:8192,temperature:.65}),
 quick:Object.freeze({label:'Rápido',description:'Respuestas breves y menor consumo de generación',num_predict:768,num_ctx:8192,temperature:.4}),
 deep:Object.freeze({label:'Detallado',description:'Mayor presupuesto de respuesta; puede tardar más',num_predict:4096,num_ctx:8192,temperature:.55})
});
export function engineProfile545(value){if(value===undefined||value===null)return 'balanced';if(!Object.hasOwn(engineProfiles545,value))throw Error('Perfil de procesamiento inválido.');return value;}
export function engineOptions545(mode,profile){if(mode==='chat'){const {num_predict,num_ctx,temperature}=engineProfiles545[engineProfile545(profile)];return {num_predict,num_ctx,temperature};}return {num_predict:mode==='memory'?500:4096,num_ctx:8192,temperature:.25};}
export function engineMetrics545(data){const result={};for(const key of ['prompt_eval_count','eval_count','total_duration'])if(Number.isFinite(data?.[key])&&data[key]>=0)result[key]=Math.round(data[key]);return result;}
