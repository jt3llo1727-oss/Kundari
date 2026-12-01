// Incremental NDJSON decoder shared by the browser and the local server.
export async function readLines557(body,onLine,{limit=500000,signal}={}){
 if(!body?.getReader)throw Error('Respuesta sin flujo.');const reader=body.getReader(),decoder=new TextDecoder();let buffer='',n=0;
 const line=s=>{if(s.trim())onLine(JSON.parse(s));};
 try{while(true){if(signal?.aborted)throw new DOMException('Cancelado','AbortError');const {done,value}=await reader.read();if(done)break;n+=value.byteLength;if(n>limit)throw Error('Respuesta demasiado extensa.');buffer+=decoder.decode(value,{stream:true});let i;while((i=buffer.indexOf('\n'))>=0){line(buffer.slice(0,i));buffer=buffer.slice(i+1);}}buffer+=decoder.decode();line(buffer);}finally{await reader.cancel().catch(()=>{});}
}
export async function chatStream557(response,onDelta,signal){
 if(!response.ok||!String(response.headers.get('content-type')).includes('application/x-ndjson')){const d=await response.json();if(!response.ok)throw Error(d.error||'No se pudo conectar con Kairumi.');return d;}
 let final=null;await readLines557(response.body,event=>{if(event.error)throw Error(event.error);if(typeof event.delta==='string')onDelta(event.delta);if(event.result)final=event.result;},{signal});if(!final)throw Error('La respuesta se interrumpió.');return final;
}
export function excerpt557(text,start=0,max=8000){const source=String(text||'').trim();if(!source)throw Error('Sin texto legible. Los documentos escaneados requieren OCR.');const offset=Math.max(0,Math.min(source.length-1,Math.floor(Number(start)||0)));return {text:source.slice(offset,offset+max),start:offset,total:source.length};}
