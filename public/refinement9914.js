// Local validation and browser export helpers. Never send document contents to a server.
export function usernameMessage9914(raw){
 const s=String(raw??'');if(!s)return '';if(/\s/u.test(s))return 'Tu nombre de usuario no puede contener espacios. Ejemplo: johana.tello o johanatello.';
 if(s.length<3||s.length>32)return 'Usa entre 3 y 32 caracteres.';
 if(!/^[a-z0-9_.-]+$/i.test(s))return 'Usa letras sin acentos, números, puntos, guiones o guiones bajos.';
 if(!/[a-z]/i.test(s))return 'Incluye al menos una letra.';return '';
}
export function loginMessage9914(raw){const s=String(raw??'').trim();return /\s/u.test(s)&&!/^[+\d().\s-]+$/.test(s)?'Escribe tu correo o tu nombre de usuario sin espacios, no tu nombre completo. Ejemplo: johana.tello.': '';}
export function usernameSuggestions9914(raw){const words=String(raw??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim().split(/[^a-z0-9]+/).filter(Boolean);return [...new Set(['.','_',''].map(sep=>words.join(sep).slice(0,32)))].filter(x=>x&&!usernameMessage9914(x)).slice(0,3);}
export function downloadFile9914(doc,url,name,host){const a=doc.createElement('a');a.href=url;a.download=name;a.rel='noopener';a.textContent='Descargar '+name;a.style.position='fixed';a.style.left='-10000px';a.tabIndex=-1;doc.body.append(a);try{a.click();}catch{}finally{a.remove();}if(!host)return null;const link=doc.createElement('a');link.href=url;link.download=name;link.rel='noopener';link.textContent='Descargar '+name;const row=doc.createElement('div');row.className='k9914-download';row.setAttribute('role','status');row.append(doc.createTextNode('Archivo preparado. Si no se descarga automáticamente, usa este enlace: '),link);host.querySelector('.k9914-download')?.remove();host.append(row);return row;}
export function printWhenReady9914(win,clean){let finished=false,timer;const done=()=>{if(finished)return;finished=true;win.removeEventListener('afterprint',done);win.clearTimeout(timer);clean();};win.addEventListener('afterprint',done,{once:true});timer=win.setTimeout(done,600000);try{win.print();}catch(err){done();throw err;}}
