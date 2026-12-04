// Bounded JSON serialization: preserve JSON.stringify semantics for parsed JSON values.
export function* jsonPieces(value,canonical=false){
 if(typeof value==='string'&&value.length>65536){yield '"';for(let i=0;i<value.length;){let end=Math.min(i+65536,value.length);if(end<value.length&&value.charCodeAt(end-1)>=0xd800&&value.charCodeAt(end-1)<=0xdbff&&value.charCodeAt(end)>=0xdc00&&value.charCodeAt(end)<=0xdfff)end--;yield JSON.stringify(value.slice(i,end)).slice(1,-1);i=end;}yield '"';return;}
 if(value===null||typeof value!=='object'){yield JSON.stringify(value)??'null';return;}
 if(Array.isArray(value)){yield '[';for(let i=0;i<value.length;i++){if(i)yield ',';yield* jsonPieces(value[i],canonical);}yield ']';return;}
 let keys=Object.keys(value);if(canonical)keys=Object.keys(Object.fromEntries(keys.sort().map(k=>[k,0])));yield '{';let first=true;for(const k of keys){if(value[k]===undefined)continue;if(!first)yield ',';first=false;yield JSON.stringify(k)+':';yield* jsonPieces(value[k],canonical);}yield '}';
}
export function jsonBytes(value){let n=0;for(const p of jsonPieces(value))n+=Buffer.byteLength(p);return n;}
