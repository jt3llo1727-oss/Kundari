// Package 13: fixed local Ollama provider, no remote URLs or user data.
import {installedModel} from './public/kairumi29.js';
export const defaultModel556='qwen2.5:3b';
export function modelName556(value=defaultModel556){if(typeof value!=='string'||! /^[a-zA-Z0-9][a-zA-Z0-9._:/-]{0,127}$/.test(value))throw Error('Nombre de modelo inválido.');return value;}
export async function probe556(model=defaultModel556,fetcher=globalThis.fetch){
 model=modelName556(model);
 try{const r=await fetcher('http://127.0.0.1:11434/api/tags',{redirect:'error',signal:AbortSignal.timeout(2500)});if(!r.ok)throw Error('Ollama no responde');const raw=await r.text();if(raw.length>200000)throw Error('Respuesta excesiva');const data=JSON.parse(raw);if(!Array.isArray(data.models))throw Error('Lista inválida');return {reachable:true,installed:installedModel(data.models,model)};}catch{return {reachable:false,installed:false};}
}
export async function autoModel556(env=process.env,fetcher=globalThis.fetch){
 if(env.KAIRUMI_MODEL!==undefined)return env.KAIRUMI_MODEL;
 const s=await probe556(defaultModel556,fetcher);return s.installed?defaultModel556:'';
}
