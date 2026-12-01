// Voice is opt-in. Use device-local Spanish synthesis; recognition can use a browser provider.
export const voiceRates549=Object.freeze([0.8,1,1.2]);
export const rate549=v=>voiceRates549.includes(Number(v))?Number(v):1;
export function voiceOptions549(synth=globalThis.speechSynthesis){return (synth?.getVoices?.()||[]).filter(v=>v.localService===true&&/^es(?:-|$)/i.test(v.lang));}
export function speak549(text,{rate=1,voice='',synth=globalThis.speechSynthesis,Utterance=globalThis.SpeechSynthesisUtterance,onError=()=>{}}={}){
 if(!synth||!Utterance)throw Error('La lectura de voz no está disponible en este navegador.');
 const voices=voiceOptions549(synth),chosen=voices.find(v=>v.voiceURI===voice)||voices.find(v=>v.lang.toLowerCase()==='es-mx')||voices[0];
 if(!chosen)throw Error('No hay una voz local en español disponible. Activa una voz española en los ajustes del dispositivo.');
 const u=new Utterance(String(text??'').trim().slice(0,12000));if(!u.text.trim())throw Error('No hay texto para leer.');u.lang=chosen.lang;u.voice=chosen;u.rate=rate549(rate);u.onerror=e=>{if(!['canceled','interrupted'].includes(e.error))onError('No se pudo reproducir la voz del dispositivo.');};synth.cancel();synth.speak(u);return u;
}
export function startDictation549({Recognition=globalThis.SpeechRecognition||globalThis.webkitSpeechRecognition,consent=()=>globalThis.confirm('El dictado del navegador puede enviar audio a su proveedor. No se envía al modelo de Kairumi hasta que confirmes tu texto. ¿Continuar?'),onText=()=>{},onError=()=>{},onEnd=()=>{}}={}){
 if(!Recognition)throw Error('Este navegador no permite dictado directo. Usa el teclado o la grabación local.');if(!consent())return null;
 const r=new Recognition();let live=true;const end=()=>{if(live){live=false;onEnd();}};
 r.lang='es-MX';r.interimResults=false;r.continuous=false;r.onresult=e=>{if(!live)return;let parts=[];for(let i=e.resultIndex||0;i<e.results.length;i++)if(e.results[i].isFinal!==false)parts.push(e.results[i][0]?.transcript||'');const text=parts.join(' ').trim();if(text)onText(text);};r.onerror=e=>{if(live&&e.error!=='aborted')onError('No se pudo reconocer la voz. Comprueba el permiso del micrófono o utiliza el teclado.');end();};r.onend=end;
 r.start();return {stop(){if(live)r.stop();},abort(){if(live){end();r.abort();}},get active(){return live;}};
}
export function appendSpeech549(current,text,max=1500){return [String(current??'').trim(),String(text??'').trim()].filter(Boolean).join(' ').slice(0,max);}
