// Voluntary beta checklist. No network requests or library/account access.
export const betaRelease567='0.57.6';
export const cases567=Object.freeze([
 ['open','Inicio y navegación','Abre Inicio, Biblioteca y Ajustes; vuelve a Inicio.'],
 ['note','Editor y persistencia','Crea un apunte ficticio, edítalo, recarga y comprueba su contenido.'],
 ['backup','Respaldo','Exporta un respaldo de prueba y verifícalo sin restaurar.'],
 ['study','Estudio y agenda','Crea tarjetas y una tarea de prueba; comprueba el repaso.'],
 ['ai','Kairumi','En Mac con IA activada, pregunta algo no privado y detén otra respuesta.'],
 ['mobile','Pantalla móvil','Abre una nota ficticia y comprueba navegación, teclado y desplazamiento.'],
 ['pet','Kiremi','Cambia un accesorio, recarga y verifica que se conserva.'],
 ['template','Plantillas','Crea un apunte con una plantilla vacía y edita sus campos.'],
 ['sync','Sincronización privada','Solo con HTTPS de confianza y cuenta ficticia: compara copias antes de transferir.'],
 ['payment','Membresías de prueba','Solo si Stripe de prueba está configurado: verifica un pedido sin dinero real.']
].map(Object.freeze));
const ids=new Set(cases567.map(c=>c[0])),statuses=new Set(['pass','fail','skip']);
const devices=new Set(['mac','iphone','ipad','windows','other','unspecified']);
const browsers=new Set(['safari','chrome','firefox','edge','other','unspecified']);
const key='kundari.beta567.'+betaRelease567;
export function cleanBeta567(input){
 const results={};for(const [id,value] of Object.entries(input?.results||{})){if(ids.has(id)&&statuses.has(value))results[id]=value;}
 return {results,device:devices.has(input?.device)?input.device:'unspecified',browser:browsers.has(input?.browser)?input.browser:'unspecified',comment:typeof input?.comment==='string'?input.comment.slice(0,1500):''};
}
export function loadBeta567(storage){try{return cleanBeta567(JSON.parse(storage.getItem(key)));}catch{return cleanBeta567(null);}}
export function saveBeta567(storage,input){try{storage.setItem(key,JSON.stringify(cleanBeta567(input)));return true;}catch{return false;}}
export function reportBeta567(input){const x=cleanBeta567(input);return {schema:'kundari.beta-report.v1',release:betaRelease567,device:x.device,browser:x.browser,checks:cases567.map(([id])=>({id,result:x.results[id]||'pending'})),comment:x.comment};}
export function mountBeta567(root,{storage,download}={}){
 if(!storage){try{storage=globalThis.localStorage;}catch{}}
 let data=loadBeta567(storage);const el=(tag,txt)=>{const node=document.createElement(tag);if(txt)node.textContent=txt;return node;};
 const head=el('div');head.className='eyebrow';head.textContent='KUNDARI · BETA PRIVADA';root.append(head,el('h2','Ayúdanos a mejorar Kundari'),el('p','Usa únicamente apuntes y cuentas ficticias. Marca lo que comprobaste en este dispositivo. Ningún resultado se envía automáticamente.'));
 const status=el('p');status.setAttribute('role','status');status.className='muted';
 const count=el('strong');const refresh=()=>{const values=Object.values(data.results);count.textContent=`${values.length}/${cases567.length} revisadas · ${values.filter(v=>v==='pass').length} correctas · ${values.filter(v=>v==='fail').length} con problemas`;};
 const store=()=>{refresh();status.textContent=saveBeta567(storage,data)?'Registro guardado en este navegador.':'No se pudo guardar localmente. Descarga tu informe antes de cerrar.';};
 const select=(label,name,options,value,onChange)=>{const field=el('label',label);field.className='k567-field';const sel=el('select');sel.name=name;for(const [v,t] of options){const o=el('option',t);o.value=v;sel.append(o);}sel.value=value;sel.addEventListener('change',()=>onChange(sel.value));field.append(sel);return field;};
 const meta=el('div');meta.className='k567-meta';meta.append(select('Dispositivo','device',[['unspecified','Sin indicar'],['mac','Mac'],['iphone','iPhone'],['ipad','iPad'],['windows','Windows'],['other','Otro']],data.device,v=>{data.device=v;store();}),select('Navegador','browser',[['unspecified','Sin indicar'],['safari','Safari'],['chrome','Chrome'],['firefox','Firefox'],['edge','Edge'],['other','Otro']],data.browser,v=>{data.browser=v;store();}));root.append(meta,count);
 const list=el('div');list.className='k567-list';for(const [id,title,desc] of cases567){const row=el('article');const detail=el('div');detail.append(el('strong',title),el('p',desc));row.append(detail,select('Resultado: '+title,id,[['','Pendiente'],['pass','Correcto'],['fail','Con problema'],['skip','No disponible']],data.results[id]||'',v=>{if(statuses.has(v))data.results[id]=v;else delete data.results[id];store();}));list.append(row);}root.append(list);
 const comment=el('label','Comentario opcional');comment.className='k567-field';const text=el('textarea');text.name='comment';text.maxLength=1500;text.rows=4;text.placeholder='Describe el problema y cómo reproducirlo, sin datos personales, contraseñas ni contenido de apuntes.';text.value=data.comment;text.addEventListener('input',()=>{data.comment=text.value;store();});comment.append(text);root.append(comment,el('p','El informe solo incluye versión, dispositivo y navegador seleccionados, resultados y tu comentario. Revísalo antes de compartirlo. El registro es local a este navegador, no a tu cuenta.'));
 const actions=el('div');actions.className='row';const exportButton=el('button','Descargar informe');exportButton.type='button';exportButton.className='btn primary';exportButton.addEventListener('click',()=>{const payload=JSON.stringify(reportBeta567(data),null,2);if(download)download(payload);else{const url=URL.createObjectURL(new Blob([payload],{type:'application/json'}));const a=el('a');a.href=url;a.download=`Kundari-beta-${betaRelease567}.json`;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),10000);}status.textContent='Informe preparado para descargar. Compártelo solo si lo deseas.';});const reset=el('button','Reiniciar revisión');reset.type='button';reset.className='btn';reset.addEventListener('click',()=>{if(!globalThis.confirm('¿Reiniciar solo los resultados y el comentario de esta revisión?'))return;data=cleanBeta567(null);saveBeta567(storage,data);root.replaceChildren();mountBeta567(root,{storage,download});});actions.append(exportButton,reset);root.append(actions,status);refresh();
}
